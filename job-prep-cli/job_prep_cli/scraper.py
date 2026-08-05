"""Polite, best-effort web scraping used to seed LLM-based generation.

Every fetch respects robots.txt, waits between requests, and degrades
gracefully: any failure is caught and the caller simply falls back to the
built-in content library. Sources are curated public links (GeeksforGeeks,
LeetCode, official docs, Wikipedia, etc.).
"""

from __future__ import annotations

import time
import urllib.request
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

USER_AGENT = "job-prep-cli/1.0 (educational research bot)"

# topic key "<section>/<filename>" -> candidate source URLs
SOURCES: dict[str, list[str]] = {
    "dsa/arrays": ["https://www.geeksforgeeks.org/array-data-structure/",
                   "https://en.wikipedia.org/wiki/Array_(data_structure)",
                   "https://leetcode.com/tag/array/"],
    "dsa/strings": ["https://www.geeksforgeeks.org/string-data-structure/",
                    "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String",
                    "https://leetcode.com/tag/string/"],
    "dsa/linked_lists": ["https://www.geeksforgeeks.org/data-structures/linked-list/",
                         "https://en.wikipedia.org/wiki/Linked_list",
                         "https://leetcode.com/tag/linked-list/"],
    "dsa/stacks_queues": ["https://www.geeksforgeeks.org/stack-data-structure/",
                          "https://www.geeksforgeeks.org/queue-data-structure/",
                          "https://leetcode.com/tag/stack/"],
    "dsa/hash_tables": ["https://en.wikipedia.org/wiki/Hash_table",
                        "https://www.geeksforgeeks.org/hashing-data-structure/",
                        "https://leetcode.com/tag/hash-table/"],
    "dsa/trees": ["https://www.geeksforgeeks.org/binary-tree-data-structure/",
                  "https://en.wikipedia.org/wiki/Binary_search_tree",
                  "https://leetcode.com/tag/tree/"],
    "dsa/heaps": ["https://en.wikipedia.org/wiki/Heap_(data_structure)",
                  "https://www.geeksforgeeks.org/heap-data-structure/",
                  "https://leetcode.com/tag/heap-priority-queue/"],
    "dsa/binary_search": ["https://www.geeksforgeeks.org/binary-search/",
                          "https://leetcode.com/tag/binary-search/",
                          "https://en.wikipedia.org/wiki/Binary_search_algorithm"],
    "dsa/graphs": ["https://www.geeksforgeeks.org/graph-data-structure-and-algorithms/",
                   "https://en.wikipedia.org/wiki/Graph_theory",
                   "https://leetcode.com/tag/graph/"],
    "dsa/recursion_backtracking": ["https://www.geeksforgeeks.org/backtracking-algorithms/",
                                   "https://leetcode.com/tag/backtracking/",
                                   "https://en.wikipedia.org/wiki/Backtracking"],
    "dsa/dynamic_programming": ["https://www.geeksforgeeks.org/dynamic-programming/",
                                "https://leetcode.com/tag/dynamic-programming/",
                                "https://en.wikipedia.org/wiki/Dynamic_programming"],
    "dsa/greedy": ["https://www.geeksforgeeks.org/greedy-algorithms/",
                   "https://leetcode.com/tag/greedy/",
                   "https://en.wikipedia.org/wiki/Greedy_algorithm"],
    "dsa/sliding_window_two_pointers": ["https://www.geeksforgeeks.org/window-sliding-technique/",
                                        "https://leetcode.com/tag/sliding-window/",
                                        "https://leetcode.com/tag/two-pointers/"],
    "dsa/sorting_searching": ["https://en.wikipedia.org/wiki/Sorting_algorithm",
                              "https://www.geeksforgeeks.org/sorting-algorithms/",
                              "https://leetcode.com/tag/sorting/"],
    "dsa/bit_manipulation": ["https://www.geeksforgeeks.org/bits-manipulation-important-tactics/",
                             "https://leetcode.com/tag/bit-manipulation/",
                             "https://en.wikipedia.org/wiki/Bitwise_operation"],
    "dsa/math_number_theory": ["https://en.wikipedia.org/wiki/Number_theory",
                               "https://www.geeksforgeeks.org/mathematical-algorithms/",
                               "https://en.wikipedia.org/wiki/Modular_arithmetic"],
    "dsa/trie": ["https://www.geeksforgeeks.org/trie-insert-and-search/",
                 "https://en.wikipedia.org/wiki/Trie",
                 "https://leetcode.com/tag/trie/"],
    "dsa/stack_based_problems": ["https://www.geeksforgeeks.org/stack-data-structure/",
                                 "https://leetcode.com/tag/stack/"],
    "system_design/low_level_design": ["https://refactoring.guru/design-patterns",
                                       "https://www.geeksforgeeks.org/software-design-patterns/",
                                       "https://en.wikipedia.org/wiki/SOLID"],
    "system_design/high_level_design": ["https://github.com/donnemartin/system-design-primer",
                                        "https://www.geeksforgeeks.org/system-design-tutorial/"],
    "system_design/scalability": ["https://github.com/donnemartin/system-design-primer",
                                  "https://en.wikipedia.org/wiki/Scalability",
                                  "https://aws.amazon.com/caching/"],
    "system_design/api_design": ["https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design",
                                 "https://developer.mozilla.org/en-US/docs/Web/HTTP",
                                 "https://graphql.org/learn/"],
    "system_design/project_based_design": ["https://github.com/donnemartin/system-design-primer",
                                           "https://www.geeksforgeeks.org/system-design-tutorial/"],
    "system_design/real_world_tradeoffs": ["https://martinfowler.com/articles/microservices.html",
                                           "https://en.wikipedia.org/wiki/Microservices",
                                           "https://github.com/donnemartin/system-design-primer"],
    "oop/classes_objects": ["https://www.geeksforgeeks.org/classes-objects-java/",
                            "https://docs.python.org/3/tutorial/classes.html"],
    "oop/inheritance": ["https://www.geeksforgeeks.org/inheritance-in-java/",
                        "https://docs.python.org/3/tutorial/classes.html#inheritance"],
    "oop/polymorphism": ["https://www.geeksforgeeks.org/polymorphism-in-java/",
                         "https://en.wikipedia.org/wiki/Polymorphism_(computer_science)"],
    "oop/encapsulation": ["https://www.geeksforgeeks.org/encapsulation-in-java/",
                          "https://en.wikipedia.org/wiki/Encapsulation_(computer_programming)"],
    "oop/abstraction": ["https://www.geeksforgeeks.org/abstraction-in-java/",
                        "https://en.wikipedia.org/wiki/Abstraction_(computer_science)"],
    "oop/overloading_overriding": ["https://www.geeksforgeeks.org/overloading-in-java/",
                                   "https://www.geeksforgeeks.org/overriding-in-java/"],
    "databases_sql/joins": ["https://www.geeksforgeeks.org/sql-join-set-1-inner-left-right-and-full-joins/",
                            "https://en.wikipedia.org/wiki/Join_(SQL)",
                            "https://www.w3schools.com/sql/sql_join.asp"],
    "databases_sql/group_by_aggregations": ["https://www.postgresql.org/docs/current/tutorial-agg.html",
                                            "https://www.w3schools.com/sql/sql_groupby.asp",
                                            "https://www.postgresql.org/docs/current/tutorial-window.html"],
    "databases_sql/acid_properties": ["https://en.wikipedia.org/wiki/ACID",
                                      "https://www.geeksforgeeks.org/acid-properties-in-dbms/"],
    "databases_sql/transactions_isolation": ["https://www.postgresql.org/docs/current/transaction-iso.html",
                                             "https://en.wikipedia.org/wiki/Isolation_(database_systems)",
                                             "https://www.geeksforgeeks.org/transaction-isolation-levels-dbms/"],
    "databases_sql/cap_theorem": ["https://en.wikipedia.org/wiki/CAP_theorem",
                                  "https://www.ibm.com/topics/cap-theorem"],
    "databases_sql/sql_vs_nosql": ["https://en.wikipedia.org/wiki/NoSQL",
                                   "https://www.mongodb.com/resources/basics/databases/nosql-explained",
                                   "https://en.wikipedia.org/wiki/Redis"],
    "databases_sql/normalization": ["https://en.wikipedia.org/wiki/Database_normalization",
                                    "https://www.geeksforgeeks.org/normal-forms-in-dbms/"],
    "core_cs/operating_system": ["https://en.wikipedia.org/wiki/Operating_system",
                                 "https://www.geeksforgeeks.org/operating-systems/",
                                 "https://en.wikipedia.org/wiki/Deadlock"],
    "core_cs/computer_networks": ["https://en.wikipedia.org/wiki/OSI_model",
                                  "https://developer.mozilla.org/en-US/docs/Web/HTTP",
                                  "https://www.geeksforgeeks.org/computer-network-tutorials/"],
    "core_cs/dbms_internals": ["https://15445.courses.cs.cmu.edu/fall2023/",
                               "https://en.wikipedia.org/wiki/B%2B_tree",
                               "https://www.geeksforgeeks.org/dbms/"],
    "web_development/frontend": ["https://developer.mozilla.org/en-US/docs/Learn",
                                 "https://react.dev/learn",
                                 "https://developer.mozilla.org/en-US/docs/Web/JavaScript"],
    "web_development/backend": ["https://nodejs.org/en/learn",
                                "https://docs.djangoproject.com/en/stable/",
                                "https://spring.io/guides"],
    "web_development/frameworks_libraries": ["https://react.dev/",
                                             "https://angular.dev/",
                                             "https://vuejs.org/guide/introduction.html"],
    "web_development/authentication_authorization": ["https://oauth.net/2/",
                                                     "https://jwt.io/introduction",
                                                     "https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies"],
    "cloud_devops/basics": ["https://docs.aws.amazon.com/ec2/",
                            "https://docs.aws.amazon.com/s3/",
                            "https://docs.aws.amazon.com/lambda/"],
    "cloud_devops/docker": ["https://docs.docker.com/get-started/",
                            "https://docs.docker.com/compose/"],
    "cloud_devops/kubernetes": ["https://kubernetes.io/docs/concepts/overview/",
                                "https://kubernetes.io/docs/tutorials/"],
    "cloud_devops/ci_cd": ["https://docs.github.com/en/actions",
                           "https://www.jenkins.io/doc/"],
    "projects/project_ideas": ["https://roadmap.sh/",
                               "https://github.com/donnemartin/system-design-primer"],
    "projects/project_architecture": ["https://12factor.net/",
                                      "https://martinfowler.com/articles/microservices.html"],
    "projects/deploying_projects": ["https://vercel.com/docs",
                                    "https://docs.aws.amazon.com/elasticbeanstalk/",
                                    "https://render.com/docs"],
    "resume_interview/resume_guidelines": ["https://careers.google.com/how-we-hire/resume/",
                                           "https://www.geeksforgeeks.org/tips-to-write-a-good-resume/"],
    "resume_interview/portfolio_tips": ["https://docs.github.com/en/get-started/quickstart/creating-a-readme",
                                        "https://www.geeksforgeeks.org/how-to-create-an-interactive-resume/"],
    "resume_interview/hr_behavioral": ["https://www.geeksforgeeks.org/hr-interview-questions/",
                                       "https://en.wikipedia.org/wiki/Situation,_task,_action,_result"],
    "resume_interview/puzzles_brainteasers": ["https://www.geeksforgeeks.org/puzzles/",
                                              "https://en.wikipedia.org/wiki/Puzzle"],
    "resume_interview/company_wise_insights": ["https://leetcode.com/discuss/interview-experience",
                                               "https://www.geeksforgeeks.org/company-interview-corner/"],
    "resume_interview/negotiation_tips": ["https://www.levels.fyi/",
                                          "https://www.glassdoor.com/Salaries/index.htm"],
    "aptitude_reasoning/quantitative": ["https://www.indiabix.com/aptitude/questions-and-answers/",
                                        "https://www.geeksforgeeks.org/quantitative-aptitude/"],
    "aptitude_reasoning/logical_reasoning": ["https://www.indiabix.com/logical-reasoning/questions-and-answers/",
                                             "https://www.geeksforgeeks.org/logical-reasoning/"],
    "aptitude_reasoning/verbal_ability": ["https://www.indiabix.com/verbal-ability/questions-and-answers/",
                                          "https://www.geeksforgeeks.org/verbal-ability/"],
    "version_control/git": ["https://git-scm.com/doc",
                            "https://www.atlassian.com/git/tutorials",
                            "https://docs.github.com/en/get-started/using-git"],
}


def _robot_allowed(url: str) -> bool:
    try:
        parsed = urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        parser = RobotFileParser()
        try:
            with urllib.request.urlopen(robots_url, timeout=5) as response:
                parser.parse(response.read().decode("utf-8", "ignore").splitlines())
        except Exception:
            # If robots.txt is unavailable we still rate-limit heavily.
            return True
        return parser.can_fetch(USER_AGENT, url)
    except Exception:
        return True


def fetch_text(url: str, delay: float = 1.5, timeout: int = 10, max_chars: int = 6000) -> str:
    """Fetch a URL and return clean visible text, or '' on any failure."""
    if not _robot_allowed(url):
        return ""
    time.sleep(delay)
    try:
        response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
            tag.decompose()
        text = " ".join(soup.get_text(separator=" ").split())
        return text[:max_chars]
    except Exception:
        return ""


def scrape_sources(topic_key: str, max_sources: int = 3) -> str:
    """Fetch reference text for a topic. Returns '' when nothing was fetched."""
    chunks = []
    for url in SOURCES.get(topic_key, [])[:max_sources]:
        text = fetch_text(url)
        if text:
            chunks.append(f"Source: {url}\n{text}")
    return "\n\n".join(chunks)
