const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");

const html = fs.readFileSync(path.join(__dirname, "..", "app", "index.html"), "utf8");
const match = html.match(/function parseCSV\(text\)\{[\s\S]*?\n\}/);
assert.ok(match, "parseCSV function must exist in index.html");
const parseCSV = new Function(`${match[0]}; return parseCSV;`)();

test("parses ordinary fields", () => {
  assert.deepEqual(parseCSV("a,b\n1,2"), [["a", "b"], ["1", "2"]]);
});

test("parses quoted commas", () => {
  assert.deepEqual(parseCSV('a,b\n1,"two, too"'), [["a", "b"], ["1", "two, too"]]);
});

test("parses escaped quotes", () => {
  assert.deepEqual(parseCSV('a\n"say ""hi"""'), [["a"], ['say "hi"']]);
});

test("preserves newlines inside quoted fields", () => {
  assert.deepEqual(parseCSV('a,b\n1,"two\nlines"'), [["a", "b"], ["1", "two\nlines"]]);
});

test("handles CRLF row endings", () => {
  assert.deepEqual(parseCSV("a,b\r\n1,2\r\n"), [["a", "b"], ["1", "2"]]);
});

test("preserves trailing empty fields", () => {
  assert.deepEqual(parseCSV("a,b,\n1,2,"), [["a", "b", ""], ["1", "2", ""]]);
});

test("rejects unclosed quoted fields", () => {
  assert.throws(() => parseCSV('a\n"bad'), /unclosed quoted field/i);
});

test("rejects quotes inside unquoted fields", () => {
  assert.throws(() => parseCSV('a,b\nab"cd,ef'), /quote inside an unquoted field/i);
});

test("rejects characters after a closing quote", () => {
  assert.throws(() => parseCSV('a,b\n"abc"x,def'), /after a closing quote/i);
});
