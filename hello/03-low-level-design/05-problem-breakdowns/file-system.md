---
title: "File System Low Level Design"
source: https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/file-system
course: low-level-design
scraped: 2026-09-12
---

# File System Low Level Design

### Understanding the Problem

**📁 What is an In-Memory File System?**
You already know what a file system is, you use one every day. Open Finder or Windows Explorer, and you're navigating folders, creating files, moving things around. An in-memory file system is just that, minus the disk. Everything lives in RAM, which means we get to focus purely on the data structures and operations without worrying about persistence, caching, or I/O performance.

### Requirements

When the interview starts, you'll get something like:

> "Design an in-memory file system that supports creating files and directories, navigating paths, and basic file operations."

"Design an in-memory file system that supports creating files and directories, navigating paths, and basic file operations."

File systems are familiar territory, which makes this problem deceptively tricky. Everyone knows how file systems work from using their computer, so candidates often skip clarification and start designing immediately. That's a mistake. The interviewer has specific expectations about scope, and your mental model of "file system" might not match theirs.

#### Clarifying Questions

Structure your questions around what the system does, what the structure looks like, and what's explicitly out of scope.

Here's how the conversation might go:

> You: "For the hierarchy, are we dealing with a single root like Unix, or multiple roots like Windows drive letters?" Interviewer: "Single root. Keep it Unix-style with paths like /home/user/file.txt ."

**You:** "For the hierarchy, are we dealing with a single root like Unix, or multiple roots like Windows drive letters?"

**Interviewer:** "Single root. Keep it Unix-style with paths like /home/user/file.txt."

That simplifies path resolution significantly.

> You: "What operations do we need to support? I'm thinking create, delete, list contents. Anything else?" Interviewer: "Those plus move and rename. You should also be able to navigate to any path and get its contents."

**You:** "What operations do we need to support? I'm thinking create, delete, list contents. Anything else?"

**Interviewer:** "Those plus move and rename. You should also be able to navigate to any path and get its contents."

> You: "For files specifically, do they store actual content, or are they just names in the tree?" Interviewer: "They should store content. Simple string content is fine."

**You:** "For files specifically, do they store actual content, or are they just names in the tree?"

**Interviewer:** "They should store content. Simple string content is fine."

> You: "What about error cases? If someone tries to create a file at a path where the parent folder doesn't exist, or tries to delete the root?" Interviewer: "Those should throw exceptions. Use specific exception types so callers can handle different failure modes appropriately."

**You:** "What about error cases? If someone tries to create a file at a path where the parent folder doesn't exist, or tries to delete the root?"

**Interviewer:** "Those should throw exceptions. Use specific exception types so callers can handle different failure modes appropriately."

> You: "What scale are we targeting? Dozens of files, or potentially thousands?" Interviewer: "Assume tens of thousands of entries. It should stay responsive even with deep folder hierarchies."

**You:** "What scale are we targeting? Dozens of files, or potentially thousands?"

**Interviewer:** "Assume tens of thousands of entries. It should stay responsive even with deep folder hierarchies."

Worth knowing. This will influence data structure choices later.

> You: "Last question. What's out of scope? Permissions, timestamps, symbolic links?" Interviewer: "All out of scope. Focus on the core tree structure and operations."

**You:** "Last question. What's out of scope? Permissions, timestamps, symbolic links?"

**Interviewer:** "All out of scope. Focus on the core tree structure and operations."

#### Final Requirements

After that back-and-forth, you'd write this on the whiteboard:

```
Requirements:
1. Hierarchical file system with single root directory
2. Files store string content
3. Folders contain files and other folders
4. Create and delete files and folders
5. List contents of a folder
6. Navigate/resolve absolute paths (e.g., /home/user/docs)
7. Rename and move files and folders
8. Retrieve full path from any file/folder reference
9. Scale to tens of thousands of entries in memory

Out of Scope:
- Search functionality
- Relative path resolution (../ or ./)
- Permissions, ownership, timestamps
- File type-specific behavior
- Persistence / disk storage
- Symbolic links
- UI layer
```

We've scoped the problem tightly. Now we know exactly what to build.

### Core Entities and Relationships

With requirements clear, we need to identify the objects that make up this system.
