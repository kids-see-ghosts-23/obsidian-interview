// Hello Interview scraper: fetches all /learn/ pages and converts to Markdown notes
import fs from 'fs';
import path from 'path';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'hello');
const BASE = 'https://www.hellointerview.com';

const urls = fs.readFileSync(path.join(ROOT, 'final_urls.txt'), 'utf8')
  .split('\n').map(s => s.trim()).filter(Boolean).map(p => BASE + p);

// ---------- entity decode ----------
function decode(s) {
  return s
    .replace(/&nbsp;/g, ' ')
    .replace(/&quot;/g, '"')
    .replace(/&#x27;|&#39;|&apos;/g, "'")
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&#x2F;/gi, '/')
    .replace(/&(amp|#38|#x26);/gi, '&')
    .replace(/&#x([0-9a-fA-F]+);/g, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(parseInt(d, 10)));
}

function stripTags(html) {
  return decode(html.replace(/<!--[^>]*-->/g, '').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim();
}

// ---------- inline HTML -> markdown ----------
function inline(html) {
  if (!html) return '';
  html = html.replace(/<!--[\s\S]*?-->/g, '');
  // remove interactive/structural elements wholesale (they carry no prose)
  html = html
    .replace(/<script[\s\S]*?<\/script>/gi, '')
    .replace(/<style[\s\S]*?<\/style>/gi, '')
    .replace(/<button[\s\S]*?<\/button>/gi, '')
    .replace(/<svg[\s\S]*?<\/svg>/gi, '')
    .replace(/<form[\s\S]*?<\/form>/gi, '');
  let out = '';
  let i = 0;
  // strip remaining structural tags; keep only inline-level tags for the loop below
  html = html.replace(/<\/(div|p|section|figure|figcaption|li|ul|ol|h[1-6])>/gi, ' ');
  const re = /<(strong|b|em|i|code|a|br|img|span)\b[^>]*>|<\/(strong|b|em|i|code|a|span)>|<(div|p|section|li|ul|ol|h[1-6])\b[^>]*>/gi;
  let m;
  const stack = [];
  while ((m = re.exec(html))) {
    out += decode(html.slice(i, m.index));
    i = re.lastIndex;
    if (m[3]) continue; // structural open tag (div/p/li/...) — skip, keep inner text
    const tag = m[1] || m[2];
    const isOpen = !!m[1] && m[0][1] !== '/';
    if (tag === 'br') { out += '\n'; continue; }
    if (tag === 'img') {
      const src = /src="([^"]*)"/.exec(m[0]);
      const alt = /alt="([^"]*)"/.exec(m[0]);
      if (src) out += `![${alt ? decode(alt[1]) : 'figure'}](${src[1].startsWith('http') ? src[1] : BASE + src[1]})`;
      continue;
    }
    if (isOpen) {
      if (tag === 'a') {
        const href = /href="([^"]*)"/.exec(m[0]);
        stack.push({ tag, href: href ? href[1] : '' });
        out += '[';
      } else if (tag === 'span') {
        stack.push({ tag });
      } else {
        stack.push({ tag });
        out += tag === 'code' ? '`' : tag === 'strong' || tag === 'b' ? '**' : '*';
      }
    } else {
      const top = stack.pop();
      if (!top) continue;
      if (top.tag === 'a') {
        // find rest of text until closing - we already added '['; add '](url)'
        out += `](${top.href.startsWith('http') ? top.href : BASE + top.href})`;
      } else if (top.tag === 'span') {
        // nothing
      } else if (top.tag === 'code') {
        out += '`';
      } else if (top.tag === 'strong' || top.tag === 'b') {
        out += '**';
      } else {
        out += '*';
      }
    }
  }
  out += decode(html.slice(i));
  // collapse whitespace (but keep intentional newlines from <br>)
  out = out.split('\n').map(l => l.replace(/[ \t]+/g, ' ').trim()).join('\n').replace(/\n{2,}/g, '\n');
  return out.trim();
}

// ---------- find main content region ----------
// The article body lives in <div class="mdx-spacing" id="markdown"> ... </div>
function contentRegion(html) {
  const anchor = html.indexOf('<div class="mdx-spacing" id="markdown">');
  if (anchor === -1) return mainRegion(html);
  // walk divs from the anchor to find its matching close
  let depth = 0;
  const re = /<div\b[^>]*>|<\/div>/g;
  re.lastIndex = anchor;
  let m;
  while ((m = re.exec(html))) {
    if (m[0][1] === '/') depth--;
    else depth++;
    if (depth === 0) return html.slice(anchor, m.index);
  }
  return html.slice(anchor);
}

function mainRegion(html) {
  const regions = [];
  let idx = 0;
  while (true) {
    const s = html.indexOf('<main', idx);
    if (s === -1) break;
    const e = html.indexOf('</main>', s);
    if (e === -1) break;
    regions.push(html.slice(s, e));
    idx = e + 1;
  }
  if (!regions.length) return html;
  regions.sort((a, b) => (b.match(/mdx-/g) || []).length - (a.match(/mdx-/g) || []).length);
  return regions[0];
}

// ---------- block-level conversion ----------
function extractTitle(html) {
  const t = /<title>([^<]*)<\/title>/.exec(html);
  if (!t) return 'Untitled';
  return decode(t[1]).replace(/\s*\|\s*Hello Interview.*$/i, '').trim();
}

function convert(html) {
  let main = contentRegion(html);

  // drop the "chrome" header block (course label / title header inside the container)
  const chromeStart = main.indexOf('<div class="chrome"');
  if (chromeStart > -1 && chromeStart < 3000) {
    let depth = 0;
    const re = /<div\b[^>]*>|<\/div>/g;
    re.lastIndex = chromeStart;
    let m;
    while ((m = re.exec(main))) {
      if (m[0][1] === '/') depth--;
      else depth++;
      if (depth === 0) { main = main.slice(0, chromeStart) + main.slice(re.lastIndex); break; }
    }
  }

  // truncate at premium paywall boundary if present
  const payIdx = main.indexOf('id="paywalled-headers"');
  if (payIdx > -1) {
    main = main.slice(0, payIdx) + '\n\n> 🔒 **The rest of this article is available to Hello Interview Premium members only.** Read it at the source link above.\n';
  }

  // 1) find all <pre> blocks first (code) — they take precedence
  const preBlocks = [];
  {
    const re = /<pre[\s>]/g;
    let m;
    while ((m = re.exec(main))) {
      const end = main.indexOf('</pre>', m.index);
      if (end === -1) break;
      preBlocks.push({ start: m.index, end: end + 6 });
      re.lastIndex = end + 6;
    }
  }
  const inPre = (pos) => preBlocks.some(b => pos >= b.start && pos < b.end);

  // 2) find all other block-level elements outside <pre>
  const re = /<(h1|h2|h3|h4)(\s[^>]*)?>|<p(\s[^>]*)?>|<div class="mdx-p"[^>]*>|<(ul|ol|blockquote|table)(\s[^>]*)?>/g;
  const blocks = [];
  let m;
  while ((m = re.exec(main))) {
    const tag = m[1] || m[4] || (m[0].startsWith('<div') ? 'p' : 'p');
    if (inPre(m.index)) continue;
    const cls = /class="([^"]*)"/.exec(m[0]);
    const c = cls ? cls[1] : '';
    // skip sidebar/nav-ish paragraphs and UI captions / interactive widgets
    if (/truncate|cursor-pointer|text-caption|text-nav|text-\[0\.625rem\]/.test(c)) continue;
    if (/aria-label|data-hi-narration|rounded-full/.test(m[0])) continue;
    blocks.push({ tag, start: m.index });
  }

  // merge code blocks into the block stream in document order
  const allBlocks = [
    ...blocks.map(b => ({ ...b, kind: 'block' })),
    ...preBlocks.map(b => ({ start: b.start, end: b.end, tag: 'pre', kind: 'pre' })),
  ].sort((a, b) => a.start - b.start);

  // mark spans consumed by lists so nested mdx-p divs aren't emitted twice
  const consumed = [];
  for (const b of blocks.filter(x => x.tag === 'ul' || x.tag === 'ol')) {
    const openRe = new RegExp(`<${b.tag}\\b[^>]*>|</${b.tag}>`, 'g');
    openRe.lastIndex = b.start;
    let depth = 0, mm, end = -1;
    while ((mm = openRe.exec(main))) {
      depth += mm[0][1] === '/' ? -1 : 1;
      if (depth === 0) { end = openRe.lastIndex; break; }
    }
    if (end > -1) consumed.push([b.start, end]);
  }
  const inList = (pos) => consumed.some(([s, e]) => pos >= s && pos < e);

  const parts = [];
  for (const blk of allBlocks) {
    if (blk.kind === 'pre') {
      const inner = main.slice(blk.start, blk.end);
      const code = preToCode(inner);
      if (code) parts.push(code);
      continue;
    }
    const start = blk.start;
    if (blk.tag !== 'ul' && blk.tag !== 'ol' && blk.tag !== 'table' && inList(start)) continue;
    const isDiv = main.startsWith('<div', start);
    // mdx paragraphs are <div class="mdx-p"> ... </div>; everything else closes with its own tag
    const closeTag = blk.tag === 'p' && isDiv ? '</div>' : `</${blk.tag}>`;
    const end = main.indexOf(closeTag, start);
    if (end === -1) continue;
    const inner = main.slice(start, end + closeTag.length);
    const openEnd = inner.indexOf('>') + 1;
    const openTag = inner.slice(0, openEnd);

    if (/^h[1-4]$/.test(blk.tag)) {
      const level = '#'.repeat(Math.min(parseInt(blk.tag[1]) + 1, 4));
      const txt = stripTags(inner.slice(openTag.length, inner.length - closeTag.length));
      if (txt) parts.push(`${level} ${txt}`);
    } else if (blk.tag === 'p') {
      const txt = inline(inner.slice(openTag.length, inner.length - closeTag.length));
      if (txt && txt.length > 1 && !/^Login to /.test(txt) && !/^\d+ \/ \d+$/.test(txt) && !/^\d+$/.test(txt)) parts.push(txt);
    } else if (blk.tag === 'ul' || blk.tag === 'ol') {
      parts.push(listToMd(inner, blk.tag === 'ol', 0));
    } else if (blk.tag === 'blockquote') {
      parts.push('> ' + stripTags(inner));
    } else if (blk.tag === 'table') {
      parts.push(tableToMd(inner));
    }
  }
  return parts.join('\n\n');
}

// convert a single <pre> block to a fenced code block
function preToCode(inner) {
  const langM = /data-code-language="([^"]*)"/.exec(inner);
  let code;
  const lineDivs = [...inner.matchAll(/<div data-line-number="(\d+)"[^>]*>([\s\S]*?)<\/div>/g)];
  const lineSpans = [...inner.matchAll(/<span class="line"[^>]*>([\s\S]*?)<\/span>\s*(?=<span class="line"|<\/|$)/g)];
  if (lineDivs.length > 1) {
    // visualization code widget: each numbered div is one source line
    code = lineDivs.map(m => decode(m[2].replace(/<[^>]+>/g, ''))).join('\n');
  } else if (lineSpans.length > 1) {
    // API block widget: each <span class="line"> is one source line
    code = lineSpans.map(m => decode(m[1].replace(/<[^>]+>/g, ''))).join('\n');
  } else {
    const codeM = /<code[^>]*>([\s\S]*?)<\/code>/.exec(inner);
    code = codeM ? decode(codeM[1]) : decode(inner.replace(/<[^>]+>/g, ' '));
  }
  code = code.replace(/\n+$/, '');
  const lang = langM ? langM[1] : '';
  if (!code.trim()) return '';
  return '```' + lang + '\n' + code + '\n```';
}

function listToMd(html, ordered, depth) {
  const lines = [];
  const itemRe = /<li[^>]*>([\s\S]*?)<\/li>/g;
  let m, n = 1;
  while ((m = itemRe.exec(html))) {
    let content = m[1];
    // unwrap mdx paragraph divs inside list items: <li><div class="mdx-p">text</div></li>
    content = content.replace(/<div class="mdx-p"[^>]*>([\s\S]*?)<\/div>/g, '$1');
    // nested list?
    const nestedM = /<(ul|ol)[^>]*>[\s\S]*<\/(ul|ol)>/.exec(content);
    let nested = '';
    if (nestedM) {
      const idx = content.indexOf(nestedM[0]);
      nested = listToMd(nestedM[0], nestedM[1] === 'ol', depth + 1);
      content = content.slice(0, idx);
    }
    const txt = inline(content);
    const bullet = ordered ? `${n++}.` : '-';
    if (txt) lines.push(`${'  '.repeat(depth)}${bullet} ${txt}`);
    if (nested) lines.push(nested);
  }
  return lines.join('\n');
}

function tableToMd(html) {
  const rows = [];
  const rowRe = /<tr[^>]*>([\s\S]*?)<\/tr>/g;
  let m;
  while ((m = rowRe.exec(html))) {
    const cells = [];
    const cellRe = /<(td|th)[^>]*>([\s\S]*?)<\/\1>/g;
    let c;
    while ((c = cellRe.exec(m[1]))) cells.push(stripTags(c[2]));
    rows.push('| ' + cells.join(' | ') + ' |');
  }
  if (!rows.length) return '';
  const cols = (rows[0].match(/\|/g) || []).length - 1;
  rows.splice(1, 0, '|' + ' --- |'.repeat(Math.max(cols, 1)));
  return rows.join('\n');
}

// ---------- path mapping ----------
function targetPath(urlPath) {
  // urlPath like /learn/system-design/core-concepts/api-design
  const seg = urlPath.replace(/^\/learn\//, '').split('/');
  const courseMap = {
    'system-design': '01-system-design',
    'ml-system-design': '02-ml-system-design',
    'low-level-design': '03-low-level-design',
    'behavioral': '04-behavioral',
    'code': '05-dsa',
  };
  const sectionMap = {
    'in-a-hurry': '01-in-a-hurry',
    'core-concepts': '02-core-concepts',
    'patterns': '03-patterns',
    'deep-dives': '04-deep-dives',
    'problem-breakdowns': '05-problem-breakdowns',
    'in-the-wild': '06-in-the-wild',
    'concurrency': '02-concurrency',
    'course': '01-course',
  };
  const course = courseMap[seg[0]];
  if (course === '05-dsa') {
    // /learn/code/{pattern}/{problem}
    return path.join('05-dsa', seg[1], seg[2] + '.md');
  }
  let dir = course;
  if (seg.length === 3) {
    dir = path.join(course, sectionMap[seg[1]] || seg[1]);
    return path.join(dir, seg[2] + '.md');
  }
  return path.join(dir, seg[1] + '.md');
}

// ---------- fetch pool ----------
async function fetchWithRetry(url, tries = 3) {
  for (let i = 0; i < tries; i++) {
    try {
      const res = await fetch(url, {
        headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36' },
        redirect: 'follow',
      });
      if (res.status === 200) return await res.text();
      if (res.status === 404) return null;
    } catch (e) { /* retry */ }
    await new Promise(r => setTimeout(r, 800 * (i + 1)));
  }
  return null;
}

async function pool(items, worker, concurrency) {
  const results = [];
  let i = 0;
  async function run() {
    while (i < items.length) {
      const my = i++;
      results[my] = await worker(items[my], my);
    }
  }
  await Promise.all(Array.from({ length: concurrency }, run));
  return results;
}

// ---------- main ----------
const results = await pool(urls, async (url, idx) => {
  const html = await fetchWithRetry(url);
  const urlPath = url.replace(BASE, '');
  if (!html) {
    console.log(`FAIL ${urlPath}`);
    return { urlPath, ok: false };
  }
  const title = extractTitle(html);
  const md = convert(html);
  const rel = targetPath(urlPath);
  const file = path.join(OUT, rel);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const front = `---\ntitle: "${title.replace(/"/g, '\\"')}"\nsource: ${url}\ncourse: ${urlPath.split('/')[2]}\nscraped: 2026-09-12\n---\n\n`;
  fs.writeFileSync(file, front + `# ${title}\n\n` + md + `\n`, 'utf8');
  if (md.length < 500) console.log(`SHORT (${md.length}) ${urlPath}`);
  return { urlPath, ok: true, rel, title, len: md.length };
}, 5);

const ok = results.filter(r => r && r.ok);
fs.writeFileSync(path.join(ROOT, 'scraped_index.json'), JSON.stringify(ok.map(r => ({ title: r.title, url: BASE + r.urlPath, file: r.rel, chars: r.len })), null, 2));
console.log(`\nDone: ${ok.length}/${urls.length} pages scraped.`);
