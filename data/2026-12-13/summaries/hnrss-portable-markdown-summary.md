---
title: Portable Markdown
url: https://portablemarkdown.com
date: 2026-12-11
site: hnrss
model: llama3.2:1b
summarized_at: 2026-12-13T00:17:07.137394
---

# Portable Markdown

## Portable Markdown Format

### Overview
The Portable Markdown Format (pmd) is a text file format that allows for the creation and manipulation of Markdown documents. It is designed to be used in a web browser, where it is laid out according to the reference implementation.

### Key Features

* **Text and Layout**: The pmd file contains the text and layout of the document, including headings, paragraphs, tables, and images.
* **Portable**: The file is a self-contained, file-based representation of the document, making it portable and easy to share.
* **JavaScript and WebAssembly**: The file requires JavaScript and WebAssembly to be executed in the browser, allowing for dynamic rendering and interactive features.
* **Customizable**: The layout and styling of the document can be customized using CSS.
* **Dynamic Content**: The file can contain dynamic content, such as images and tables, which are rendered in the browser.

### Document Structure

The pmd file consists of the following sections:

* **Text**: The main content of the document.
* **Style**: A small subset of CSS that defines the layout and styling of the document.
* **Fonts**: The fonts used in the document, with each font section as a separate entity.
* **Pictures and Drawings**: The images and diagrams included in the document, rendered as text.
* **Tables**: The tables included in the document, with columns, rows, and cells.
* **Columns**: The blocks of text that span multiple columns.
* **Layout**: The layout of the document, specified down to the rounding of each division.

### Example

A sample pmd file might look like this:

```
# Text
## Header
### Subheader
##### Section title

## Text
This is some sample text.

## Text
This is another sample of text.

## Text
This is the end of the text.
```

### Output

The output of a pmd file will be a web page with the same layout and styling as the original document. The JavaScript and WebAssembly engine will render the dynamic content, such as images and tables, in the browser.

### Conclusion

The Portable Markdown Format is a powerful tool for creating and manipulating Markdown documents. Its customizable layout, dynamic content, and JavaScript/WASM integration make it a versatile and efficient format for web-based documents.