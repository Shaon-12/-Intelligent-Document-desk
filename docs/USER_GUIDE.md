# User Guide: How to Use the App

This guide shows where to click and what to do. If the app is not installed yet, start with the [Installation and Setup Guide](INSTALL_GUIDE.md).

**Contents:** [Open the app](#1-open-the-app) · [The screen](#2-know-the-screen) · [Upload](#3-upload-documents) · [Check and correct](#4-check-and-correct-a-document) · [Warnings](#5-understand-warnings) · [Compare](#6-compare-two-documents) · [Find](#7-find-a-document) · [Download](#8-download-your-data) · [Problems](#9-if-something-goes-wrong)

## 1. Open the app

1. Make sure the app is running ([how to start it](INSTALL_GUIDE.md#every-day-use)).
2. In your web browser, go to <http://localhost:8000>.
3. Click the **gear icon** (top right), then **Advanced**.
4. Type your password in **App access key** and click **Save**. Click **Close**.

You need to enter the key again after closing the browser tab.

## 2. Know the screen

| Where | What you see |
|---|---|
| Top right | AI status (**Basic mode** means no AI), **Connect AI** and the **gear icon** (Settings) |
| Below the top bar | Four boxes: **Documents**, **Needs review**, **Completed**, **Failed**. Click one to show only those files. Click **Documents** to show all. |
| Left | **Upload documents**, search, filters and your list of files |
| Middle | A preview of the original file |
| Right | **Extracted details**: the information the app read, which you can edit |

On a wide screen you can drag the dividers to resize these areas. On a narrow window, use the **Documents**, **Preview** and **Details** tabs, or the documents icon at the top left.

## 3. Upload documents

1. Click **Upload documents** on the left.
2. Select one or more files and click **Open**.

You can also drag files onto the documents list on the left.

Each new file moves through these statuses:

| Status | What it means | What to do |
|---|---|---|
| **Queued** | Waiting its turn | Wait |
| **Processing** | Being read | Wait |
| **Completed** | No problems found, or you approved it | Check important values |
| **Needs review** | A person should check something | Open it and read the warnings |
| **Failed** | The file could not be read | Open it and click **Retry processing** |

## 4. Check and correct a document

1. **Click the file** in the list on the left.
2. **Look at the preview** in the middle. For PDFs, use the arrows below it to change pages, and **+** or **−** to zoom. Some file types show the extracted text instead.
3. **Check Document type** at the top right. Choose another if it is wrong. The boxes below change to suit the type.
4. **Compare each box** with the original. To correct one, click in it and type. Dates use the form year-month-day, for example 2026-12-31.
5. **Fix item rows** if the document has a table. Use **Add row** for a missing item, or the **bin icon** to remove a wrong one.
6. **Save your work** with the buttons at the bottom:

| Button | When to use it |
|---|---|
| **Save draft** | You changed something and want the app to check it again. It is greyed out until you make a change. |
| **Approve** | You have checked everything and accept it. The file becomes **Completed**, even if warnings remain. |

**Save before opening another file**, or your changes will be lost. An **Unsaved** label reminds you.

**Reprocess** (top right) reads the file again. It can replace your corrections.

## 5. Understand warnings

Warnings appear in an amber box above the details.

| Warning | What to do |
|---|---|
| Subtotal + tax does not equal total | Check the three amounts |
| Line items do not add up | Look for a missing or misread row |
| Quantity x unit price does not equal amount | Check that row |
| Invalid (field name) | Correct the format of that value |
| Duplicate invoice or document | Check you have not uploaded or paid it already |
| Scan quality is low | Check all values, or upload a clearer scan |
| Unknown or guessed document type | Choose the right **Document type** |
| Balance does not match | Check the bank statement amounts |
| Transaction rows could not be read | Compare the list with the original |

## 6. Compare two documents

Use this, for example, to check an invoice against a spreadsheet. Upload both first and wait until they finish.

1. Click the first document in the list.
2. On the right, scroll down to **Cross-check against another document**.
3. Choose the second file. The result appears near the top of the details.

| Result | Meaning |
|---|---|
| Match | The compared details agree |
| Mismatch | Some details differ. They are listed beside the result. |
| Not found | The spreadsheet has no row with this document's number |
| Ambiguous | More than one row has that number |
| Cannot compare | The first document has no identifying number |

## 7. Find a document

All of these are on the left, above the file list.

- **Search documents:** type a name, number or word. Click the **X** to clear it.
- **All categories** and **All document types:** choose one to narrow the list.
- **Search by meaning:** tick this and type what you are looking for to find related files.
- **Load more:** shown at the bottom of a long list.

## 8. Download your data

**One document:** open it and click **Export** at the bottom right. This saves a JSON file.

**Several documents, or Excel:**

1. Click the **gear icon**.
2. Click **Export data…**.
3. Choose **Excel**, **CSV** or **JSON**.
4. Under **Include**, choose all documents, a category, a type or individual files.
5. Click **Download**. The file goes to your browser's download folder.

## 9. If something goes wrong

| Problem | What to do |
|---|---|
| `Enter your App access key in Settings → Advanced (this is not the AI API key)` | Enter your [access key](#1-open-the-app) again |
| A file shows **Failed** | Open it, read the message, then click **Retry processing** |
| **AI: connection issue** at the top | Click the gear icon and check your AI settings |
| The page does not open | Check that the app is running |

More help: [Solve problems](INSTALL_GUIDE.md#solve-problems).
