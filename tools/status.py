import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://arunkaushikdev.github.io/digibook-site/"
PLAY_URL = ""
MS_URL = "https://apps.microsoft.com/detail/9NNS3ZCMTNHG"
UPDATED = "31 Dec 2026, 13:45 IST"

SUMMARY = [
    ("Platform", "Android and Windows", "Windows app is on the Microsoft Store"),
    ("Build", "Android 1.10.0, Windows 1.0.18", "Pre-release, early access"),
    ("Last update", "31 Dec 2026", "13:45 IST"),
]

FIXED = [
    ("31 Dec 2026", [
        ("13:40", "New", "Alert tone: on Android, pick the alert tone from the list of tones on your phone, inside the app. The chosen tone plays for new alerts and the daily summary, and its name is shown."),
        ("13:36", "New", "A small banner slides in at the top when a new alert arrives, on any screen. Tap it to open the alerts. Several alerts show as one banner, a second banner waits 15 seconds, and nothing shows while the app is in the background or locked."),
        ("13:30", "New", "On Android, the bell on Home is filled while alerts are unread and swings when a new one arrives. An optional alert sound with the alert on the lock screen is off by default and is switched on in the alert settings."),
        ("13:19", "Change", "Save stays off until the fields a form needs are filled, in every form on Android, such as a bill, a payment, a voucher, a ledger, an item or a master."),
        ("13:10", "Fix", "The close button of slide up sheets works again on Android."),
        ("13:04", "Change", "Home on Android shows its key figures in compact cards with the change against the previous period, or the overdue amount."),
        ("12:58", "New", "Privacy and Typing in Android settings. Privacy hides the app content in screenshots and in the recent apps list. Typing sets the capital letters for names."),
        ("12:35", "Change", "Icon tiles on Android have a soft border in their own colour."),
        ("11:54", "Change", "Check and repair data also covers the dates and licences that alerts depend on."),
        ("11:42", "Change", "Home on Android has a fixed top with a green gradient. The Sales card is a deep green with the amount counting up, and the charts below reveal themselves as they come into view. The motion stops when the phone has Reduce motion on."),
        ("03:10", "Change", "Messages on Android use the Digibook dialogs everywhere, not the phone alert."),
        ("03:02", "Change", "The item packing shows after the item name everywhere on Android."),
        ("02:52", "Change", "When you delete several rows on Android, rows that cannot be deleted are checked first and the Delete button is not offered for them."),
        ("00:04", "Change", "Alert settings open from the header of Notifications on Android, with a corrected icon and card."),
        ("02:47", "Release", "These changes are in Windows 1.0.18, which goes to the Microsoft Store after testing. Android keeps version 1.10.0 until its next store build and carries the same changes wherever they apply to a phone."),
        ("02:39", "New", "Delete several at once: tick rows in Items, Ledgers, ledger groups, Bundles, Godowns, Item companies, Other masters, Route, Area, Salesman, Transport, Scheme, Discount master, Sales types and the ledgers of a group, then delete them together. On mobile press and hold a row. Every row follows the rules of deleting one, so a party or item with entries is kept and the list shows why."),
        ("02:39", "Safety", "A sales type used on a bill can no longer be deleted. Mark it inactive instead."),
        ("02:24", "Change", "Items list shows the stock number and its units in two columns, like 55:5 and STRIP:TAB, and the item export follows the same split."),
        ("02:16", "Fix", "When returns adjusted on a bill are more than the bill, the Total and Due show the credit left, for example -186.00, instead of a wrong zero, on the bill, in its form and in the amount in words."),
        ("02:05", "Fix", "Errors stay in view: on Windows a red bar at the bottom holds the message until you close it, and on Android the message stays on screen longer."),
        ("02:03", "Change", "The advance window shows the amount received, besides what is still available to adjust."),
        ("01:44", "New", "The item box lists items or bundles, with a toggle between them, so a bundle no longer mixes into the item list."),
        ("01:35", "New", "Brk/Exp receive challan: the sale side of breakage and expiry, with its own number series, print title and menu entry. It converts to the Brk/Exp receive and is adjusted when you save the sale."),
        ("01:27", "Change", "A line that comes from a Brk/Exp challan shows Brk/Exp and not R, which stands for a return."),
        ("01:20", "New", "Open Brk/Exp issue challans of the supplier are offered when you save a purchase, to adjust them as a debit note."),
        ("01:01", "New", "All ledgers: press F7 on Windows or tap the All ledgers chip on Android in the party box of a bill, to pick a ledger outside the usual customer or supplier list."),
        ("00:42", "Change", "The stock entry of a challan turns into the entry of the bill made from it, and Brk/Exp documents carry their own name in stock entries, registers, conversions and print titles."),
        ("00:17", "Change", "Bill detail on Windows shows Batch, Expiry and MRP columns, and the challan of every line, also on older bills."),
    ]),
    ("30 Dec 2026", [
        ("23:50", "Change", "Brk/Exp issue detail shows the challans it was made from, its own challan number and a green Completed."),
        ("23:09", "Change", "Brk/Exp receive and issue carry an Entry no. and a required Challan no, with the system number shown greyed out and kept when challans are picked."),
        ("22:41", "Change", "Check and repair data accepts Brk/Exp issue challans."),
        ("21:48", "New", "Brk/Exp issue challan: a stage before the Brk/Exp issue, with the supplier challan number and no Godown field."),
        ("21:34", "Change", "Stock of the Scrap godown is hidden from the batch lists of sale and other bills."),
        ("21:16", "New", "Salt, HSN and Station are pick lists in the item and ledger forms, and F5 shows outstanding in the ledger statement."),
        ("18:59", "New", "Price list reports: whole, company wise, salt wise and category wise."),
        ("18:55", "New", "Supplier vs company and Company vs supplier purchase reports."),
        ("18:39", "New", "Ease of GST: update the GST rate and HSN of many items, and the GSTIN and type of many parties, in one screen."),
        ("18:24", "New", "Shortage report: whole, supplier wise and company wise."),
        ("18:19", "New", "Other masters: salt, category, HSN and station lists with rename and delete, showing how many items or ledgers use each."),
        ("18:03", "New", "Windows keyboard, phase 2 and 3: F2 new, F3 modify, F4 open, F5 search, F10 filter and Delete on lists, an item popup, batch details and register, and search modes."),
        ("17:42", "New", "Windows keyboard: a default key set with Master, Transaction, Accounts, Books and Stock menus and direct keys, with the classic set still available."),
        ("17:25", "Change", "Every item quantity is shown in the colon format, like 55:5 for strips and tablets."),
        ("02:57", "Release", "These changes are in Android 1.10.0 and Windows 1.0.17, which go to the stores after testing. Android 1.10.0 also carries everything listed since 1.9.0."),
        ("02:45", "Fix", "Share on a godown page now opens the share sheet with the PDF, and Print, Export and Share follow the tab you are on."),
        ("02:36", "New", "Godown transactions: a Transactions tab on every godown lists each movement in and out, sale, purchase, transfer, adjustment, return and Brk/Exp, with number, party, item, batch, In, Out and the running balance. Search it, pick the dates and open the bill or transfer from the row. The same list is in Reports, Stock, Godown transactions, with a Godown column and a filter."),
        ("02:28", "Change", "Item detail: smaller stat cards, a batch table that scrolls inside a fixed height, and a stock entries table that fills the rest of the page."),
        ("02:26", "New", "Open a stock adjustment to see it, modify it or delete it, with the same used-batch protection as a transfer. Transfers and adjustments list Created on and Last modified."),
        ("02:09", "New", "Open a stock transfer to see its godowns, items, batches and notes, then modify or delete it. Modify keeps the number and Delete moves the stock back, and both refuse when the stock was already used in the other godown."),
        ("02:02", "Fix", "The New transfer screen no longer crashes when it focuses the first field."),
        ("01:51", "New", "Open an item in a godown to see its batches with expiry, quantity and value, only the share held in that godown. Negative and unbatched stock is listed too, so the batches add up to the item."),
        ("01:39", "Fix", "Stock can no longer go below zero in a batch. A sale, adjustment, transfer or stock edit that needs more than a batch holds is refused with the batch, the stock and the quantity needed, unless negative stock is allowed in Settings."),
        ("01:23", "New", "Breakage and expiry receive and issue, with the Scrap godown and their own number series, for stock that comes back damaged or expired and goes out to the supplier."),
        ("01:08", "Change", "Check and repair data recreates all standard sale types, tax sections, settings, default godowns and number series, heals inactive or moved defaults, and checks bills, returns, vouchers, payments, negative stock, orphan references, owner and PIN."),
        ("00:42", "Change", "A new company starts with a Scrap godown besides Main Godown."),
        ("00:22", "Change", "Printed, shared and exported bills show multi unit quantities as STRIP:TAB like stock, and show the returns adjusted with the total after them."),
    ]),
    ("29 Dec 2026", [
        ("23:56", "New", "A purchase adjusts open purchase return challans as debit notes, and a sale adjusts open sale return challans as credit notes, showing them as R rows. Totals, due and status count the returns adjusted, and bill lists show the total after returns."),
        ("22:15", "New", "Credit and debit notes pick pending return challans as soon as the party is chosen. Return challans take an entry number and a required challan number, and a bill must match its challan and party."),
        ("21:50", "New", "Upload masters: upload ledgers, items and other masters from Excel or CSV with templates, an animated reading step, a preview to accept or reject each row, filters by status, a clear end screen with failed rows, and a note on which masters to upload first."),
        ("16:36", "New", "Check and repair data: an integrity check of the saved data with safe repair, an audit trail and a warning on Home, shown with a step by step gears animation."),
        ("14:43", "New", "Modern Home: a period board, KPI tiles, a trend line, and a pie and ring chart with details on click, with quick link shortcuts in the corner."),
        ("14:26", "New", "Windows: change any keyboard shortcut in Settings, Keyboard, with a swap on a clash and a reset."),
        ("13:36", "New", "Reports are grouped by kind with cards or a list, and every report has a search and column filters with live totals. New registers: party-wise, returns, receipts, payments, contra and journal, and the supplier invoice number in the purchase register."),
        ("12:37", "Change", "A backup from a newer version of the app now warns instead of blocking, and newer backups on Google Drive are tagged."),
        ("02:46", "Release", "These changes are in Android 1.9.0 and Windows 1.0.16, which go to the stores after testing. Android 1.9.0 also carries everything listed since 1.8.0."),
        ("02:37", "New", "Sale return challan and Purchase return challan, with their own numbers. A sale return challan brings stock back and a purchase return challan sends it out, with no change to the party balance. Return details works on them, an open challan counts against the bill, and it converts to a credit note or debit note without moving the stock again."),
        ("02:28", "Change", "Left to return in Return details also shows the free quantity that comes along, like 10 PCS + 2."),
        ("02:25", "New", "Debit note: return from stock. Return details finds batches that expire before a date, items or batches not sold for some days, or stock at most a quantity, with a tick for stock bought from this supplier. Tick the batches and the line window opens for each, with the rate and discount of the last purchase of that batch."),
        ("02:16", "Change", "A debit note follows the stock rule of a sale: it cannot return more than the stock of a batch."),
        ("02:13", "Change", "Debit note wording says supplier and bought, and starts with a batch that is in stock."),
        ("02:05", "Change", "A credit note takes the rate and discount last sold for the batch, and they follow when the batch is changed."),
        ("01:55", "New", "Return details button on credit and debit notes to open the window again, for example after removing the lines."),
        ("01:31", "Fix", "The batch picked from a bill shows even when it is out of stock, and Enter on the batch no longer stops at the out of stock tick."),
        ("01:28", "Change", "Items ticked in Return details open their line window one by one, with the batch already picked."),
        ("01:22", "New", "A warning when a return quantity is above what is left on the bill, and the line is not saved."),
        ("01:19", "Change", "The deal of a bill line shows in its smallest ratio, like 5 + 1."),
        ("00:43", "New", "Return details window on credit and debit notes: return against a bill, with its items listed to tick and what is left to return on each."),
        ("00:34", "New", "A free scheme gives the free quantity in proportion and fills the Free quantity box."),
        ("00:24", "Change", "A credit note opens the line window as soon as an item is picked, and picks the batch last sold to the customer."),
    ]),
    ("28 Dec 2026", [
        ("23:54", "Change", "A credit note and a debit note fill the free quantity from the original deal."),
        ("23:21", "Change", "Item batches: sold out batches are hidden and shown with a tick in the batch list, negative ones stay in view, and stock is shown as strip:tab."),
        ("22:51", "Change", "A new batch on a credit note starts from the default MRP and rates of the item."),
        ("22:32", "Change", "A warning when a return batch was never traded with the party, and discount amounts follow the quantity and unit."),
        ("22:06", "New", "A new batch typed on a credit note asks before it is created."),
        ("21:55", "Change", "Credit and debit note numbers are filled in, continue the last typed number, and ask when left empty. A debit note refuses a batch that is not in stock."),
        ("01:57", "Release", "These changes are in Android 1.8.0 and Windows 1.0.15, which go to the stores after testing. Android 1.8.0 also carries everything listed since 1.7.0."),
        ("01:51", "New", "Carried forward summary in Financial year: for party balances, cash and bank, stock and GST it shows last year closing, the new opening and whether it was carried, started from zero or does not match, with buttons to the Trial balance and Balance sheet. A notification tells you for 30 days after a new year starts."),
        ("01:46", "Fix", "Settings pages on Windows reload when you switch company, so each company shows its own financial year."),
        ("01:33", "New", "Print and share templates for sale vouchers, purchase vouchers, credit notes and debit notes, set up like the bill templates."),
        ("01:27", "New", "Stock reports are grouped. Current stock, Godown stock and Company stock sit with a new Stock valuation (purchase, average cost, sale and MRP value), Dump stock for items that have not sold in 30 to 365 days, Near expiry and Expired stock."),
        ("01:21", "New", "Accounting vouchers: a sale voucher or purchase voucher with free text lines and different GST rates and no items or stock, and credit notes and debit notes with only the party, date, note number, amount and reason. The GST reports include sale and purchase vouchers."),
        ("00:59", "Change", "A new sale challan suggests the next number from the last one you typed."),
        ("00:47", "Change", "The sale challan asks for the customer order number by default, fills its own number and offers the system number when you leave it empty. Challan lists name the reference Challan no and the system number column System no."),
        ("00:10", "New", "A bill lists the challans it was made from on its detail and print, and item history and the item register show the bill a challan went into."),
    ]),
    ("27 Dec 2026", [
        ("23:48", "New", "When you pick a party on a bill, a dialog asks about its pending challans. Sale challans can be converted together, and several purchase challans of one supplier can be billed together with the supplier locked."),
        ("23:39", "Change", "Purchases show the supplier invoice number everywhere, with the system number kept as a reference. The purchase list has a Supplier invoice no column and search, and the number is required on a purchase bill."),
        ("22:38", "Change", "Items with two units show stock and ledger balances in both, like 12 STRIP 5 TAB (125 TAB). The item stock ledger uses STRIP:TAB notation."),
        ("22:16", "New", "Challan settings: supplier challan no is required, with a list column and search, and the sale challan can ask for the customer order no. A missing supplier challan no asks you to enter it or keep a draft."),
        ("22:03", "New", "Purchase challan carries the bill discount and landing charges to the bill, and checks a batch rate below cost."),
        ("22:00", "Change", "The separate Delivery challan document is gone. Old ones become Sale challans."),
        ("17:25", "Release", "These changes are in Android 1.7.0 and Windows 1.0.14, which go to the stores after testing. Android 1.7.0 also carries everything listed since 1.6.1."),
        ("17:15", "New", "Modify a batch from the item: a pencil icon beside the batch number opens a window to change the manufacturing and expiry month, MRP, purchase rate and Rate-A to Rate-F. The batch number can be changed too while no bill or stock entry uses the batch. Every change goes to the audit log."),
        ("16:52", "New", "Item opening works batch by batch: batch number, manufacturing and expiry month from a calendar, quantity in every unit such as STRIP and TAB, MRP, purchase rate, cost and Rate-A to Rate-F. Rates are typed per the unit you choose, a new batch starts from the rates of the item, and the history names each batch and what changed."),
        ("16:39", "New", "Print templates for the Ledger statement and the Outstanding statement, and a message template for sharing the outstanding statement."),
        ("16:28", "New", "Share the outstanding statement as a PDF with a message. Every printed page now ends with the line Billed with Digibook."),
        ("16:21", "New", "Print the outstanding statement on A4 or A5, portrait or landscape. Master settings has a Ledger page to choose what it shows, including the number of bills, due date, received, amount in words, signature and only overdue bills."),
        ("16:12", "Change", "The Outstanding window shows the bill value of an opening bill as the invoice amount and the part already paid as received."),
        ("15:49", "New", "Opening bills with a due date: a debtor or creditor that is kept bill by bill gets its opening bills in the opening window and in the ledger form, and the Outstanding window counts overdue days from the due date."),
        ("15:35", "New", "Opening balances of every ledger and item in one list, with the last change and a history of each change. The Books menu holds ledger books, entry books and outstanding lists, and opens with Alt+Y on Windows."),
        ("14:40", "New", "Ledger Outstanding view with invoice amount, received, overdue days, pending, Dr or Cr after every amount, and unadjusted advances in their own list."),
        ("14:29", "Change", "In a ledger statement, entries of one date follow the order they were made."),
        ("14:20", "New", "A sale or purchase bill asks to adjust the advance of the party when it is saved."),
        ("14:11", "Change", "A new sale bill starts with the next bill number filled in, and due days start at 0 so the due date is the invoice date."),
        ("13:48", "New", "Receipt, payment, contra and journal vouchers have their own number with the next number of the series filled in. Typing your own number continues the series, and leaving it empty asks first."),
        ("13:30", "New", "Contra and journal show the balance of each account and the balance after the entry, in green when settled, amber while some is left and red below zero."),
        ("13:08", "Change", "Receipts are green, payments are red and part-paid dues are amber in the lists."),
    ]),
    ("26 Dec 2026", [
        ("03:25", "Release", "These changes are in Windows 1.0.13, which goes to the Microsoft Store after testing. Android keeps 1.6.1 until its next build."),
        ("03:22", "Change", "The separate Expense voucher is gone. Record an expense as a payment to its ledger, such as Petrol, Rent or Salary. Old expenses turn into payments to their ledger by themselves, with the same effect on your books, and their GST becomes input GST lines. Profit and loss and the GST report read these payments, and the Expense report is removed."),
        ("03:22", "New", "Any ledger can be the first line of a receipt or a payment, not only cash, bank, a customer or a supplier."),
        ("03:10", "New", "A remark on each adjusted bill and on each new reference of a receipt or payment. It shows under its row in the view and on the print."),
        ("02:51", "Change", "The view and print of a receipt or payment list the party line first, then cash or bank, then the other lines."),
        ("02:39", "New", "Every party line of a receipt or payment can adjust its own bills or make a new reference. Alt+I opens the bills of a line on Windows."),
        ("02:22", "New", "Money kept on account shows as a new reference on receipts and payments."),
        ("02:15", "Change", "Deleting a bill that has receipts or payments adjusted against it now warns first instead of blocking."),
        ("01:51", "New", "A print layout and a Receipts and payments template for vouchers. Share a receipt or a payment as a message on Android."),
        ("01:42", "New", "Receipts and payments open in a view screen with their Dr and Cr lines and the bills settled, with Print, Share and Export."),
        ("00:58", "New", "Receipt and payment lines: split the amount across cash, bank, discount or any ledger. Each line can be Dr or Cr and can be switched, and debit must equal credit. On Windows the lines are a table and Alt+E adds a line."),
        ("00:33", "Safety", "No entry can be dated before the start of the current financial year or after its end. The calendar shows only that year, typed dates snap to its start, and every sale, purchase, voucher and stock entry is checked."),
        ("00:07", "Change", "The receipts and payments list shows payment mode, narration, Received in or Paid from, and Cheque status. Windows has a Voucher settings page."),
    ]),
    ("25 Dec 2026", [
        ("23:55", "New", "Receipt and payment: type the amount first, then adjust it against bills or keep it as advance. Ticked bills share the amount as you type, unticking moves it to the others, and no more bills can be ticked once everything is adjusted. Narration sits at the bottom."),
        ("22:02", "Change", "Previous and Next stay visible at the bottom of the ledger and item forms on Windows."),
        ("21:41", "Change", "Vouchers and Inventory have a menu tree like Bills, with list screens in the same look. The reorder button is named Order low stock items."),
        ("17:20", "New", "Share a bill with a message from a template. On Windows the share sheet opens with the PDF attached, and a phone number is optional."),
        ("16:09", "New", "Print templates: seven presets, a preset gallery with live preview, a designer for your own templates, logo position, bank and UPI line, and a footer note. The print window remembers the template for each kind of document and shows the right page size and margins."),
        ("15:22", "Change", "Row actions are coloured icons everywhere, a bill asks before it is left with unsaved lines, and Windows icons are cleaner."),
        ("14:51", "New", "The bundle name shows on the lines of a sold bundle, with a Sale setting that is on by default."),
        ("13:09", "Change", "Bills menu as a tree with shortcuts, one bill type per list screen with stats and a status filter, and Delivery challan as its own document. The old challan is the Sale challan."),
        ("13:33", "New", "Bill settings: choose the list columns and bill line columns for each bill group. Bill tagging, Bill amount and Rate check sit under Bill settings."),
        ("03:15", "New", "The sale bill number has its own series, with the next number filled in and a popup when it is left empty."),
        ("02:29", "Change", "Units are named Unit 1, Unit 2 and Unit 3. Item prices are entered per the bigger unit and batch rates follow the unit of the line. The MRP shows its unit, and the rate stays for the bigger unit whichever unit the quantity is in."),
        ("01:09", "New", "Stock check on a sale: warn only, block, or as set on each item, which is the default. An out of stock popup opens when the quantity is typed, and a sale that goes below zero asks Save anyway."),
        ("01:01", "New", "Item settings on one page with a hover help on every option. The item screen shows a batch table with expiry status, rates and margin, and the columns can be chosen."),
        ("00:17", "New", "Sale bill: Due days like the purchase bill, and a Local or Central sales type picked from the party and the place of supply."),
    ]),
    ("24 Dec 2026", [
        ("23:55", "New", "Bundle is a set of items: picking it on a bill adds its items as normal lines, in the unit you choose. Bundles can carry free items, be kept for one party and have a valid till date. Windows has Master with Ledger, Items and Bundle, and Ctrl+F6 opens the bundles."),
        ("22:06", "New", "TDS on a purchase bill is worked out by itself from the thresholds and the PAN rate, and the amount can be changed by hand."),
        ("14:28", "New", "Android has an About screen with the version, privacy policy and terms, and a Create tray with Masters and Stock groups."),
        ("14:11", "Change", "Google Drive backup is open to everyone during the free period. A backup can be deleted from the phone, and an expired Google sign-in is renewed by itself."),
        ("12:40", "New", "A new first screen on Android with animated choices and a restore sheet."),
        ("12:33", "Fix", "The app closed when a phone was disconnected from the Main PC. It stays open now."),
        ("03:10", "Change", "Privacy Policy and Terms of Use now explain Google Drive backup: the one Drive permission, what is sent, the optional backup password, what stays on your device and how to delete backups."),
        ("02:55", "Release", "These changes are in Android 1.6.1 and Windows 1.0.11, which go to the stores after testing."),
        ("02:52", "New", "Payment narration on sale and purchase bills. It is saved with the payment of the bill and kept when the bill is saved again."),
        ("02:46", "Change", "Windows bill form: Payment, Transport and Notes are separate cards, and the repeated field labels are gone."),
        ("02:39", "New", "Paid from and Received in: choose which cash or bank ledger a payment goes from or a receipt comes into, on sale and purchase bills, payments, receipts and expenses. The list shows the ledgers you made under Cash-in-Hand and Bank Accounts, and the books follow the one you pick."),
        ("02:39", "Change", "Payments, receipts and expenses call the note field Narration."),
        ("02:28", "Fix", "A purchase bill with 0 due days now gets the invoice date as its due date instead of an empty one."),
        ("02:25", "Fix", "The purchase bill form on Windows opened with an error after the Due days field was added. It opens again."),
        ("02:23", "New", "Due days on a purchase bill, up to 90. The days fill from the credit days of the supplier, and the due date is worked out from them and follows the invoice date."),
        ("02:12", "New", "LR / GR date with the transport details of a bill."),
        ("02:06", "New", "Transport details on every bill and document: transport, delivery by, LR / GR number, vehicle number and cases. They fill from the ledger and show on the bill and on the print. An e-way bill number already saved on the bill is kept."),
        ("01:50", "New", "Landing cost per unit on purchases: tick the charges that belong to the cost of the goods and they are shared over the items by value or by quantity. The item details show the landing cost of each unit."),
        ("01:38", "Change", "An other charge can be a minus amount, to deduct something."),
        ("01:33", "Change", "Other charges can be picked from every ledger and carry no GST."),
        ("01:27", "New", "Other charges on a bill, such as freight or cartage. Each charge picks a ledger and an amount, and they show under Total followed by the Grand total. The books post each charge to its own ledger."),
        ("00:48", "Change", "A bill line shows the amount and the new rate after each discount step."),
        ("00:37", "New", "Party item discounts 1, 2 and 3 run one after another on a bill line, and a second discount can be typed on the line itself."),
        ("00:08", "New", "Purchase lines take the item discounts of the supplier."),
    ]),
    ("23 Dec 2026", [
        ("23:56", "Change", "Bill discount and the automatic party discounts skip service items."),
        ("23:50", "Fix", "A service item needs no quantity on a bill line, and a missing quantity on other items now shows an error."),
        ("23:33", "New", "The item details show the net rate and the net cost per unit, with and without GST."),
        ("23:24", "New", "Item details while billing: a window that shows how a line is worked out, with gross, discount, GST, net rate and profit. On Windows it opens on a click or Enter on a line and Up and Down move between lines, and Ctrl+I shows a strip of it on the bill form. On Android it is a card on the line form with the code, barcode, salt, schedule and batches."),
        ("22:52", "Fix", "Windows shows a calm error screen with details you can copy, instead of a blank page, when something goes wrong."),
        ("22:34", "Change", "On Windows the GST heading chip of a bill sets Incl. or Excl. for every line, and each line has its own chip. Android has the same choice with Rate is on the line form. Both remember the choice for sale and purchase bills."),
        ("21:56", "Change", "On an including GST bill the Subtotal and Discount are worked out on the value without GST, and the Subtotal is the sum of the line amounts."),
        ("21:11", "Change", "New bills always start as including GST. The company setting for the rate and the Rates are box on a bill are removed, because the choice is on the line now."),
        ("21:01", "New", "Restore from Google Drive on the first screen of a new PC or phone, and list the Drive backups of every company there."),
        ("20:35", "New", "Back up to your own Google Drive and restore from it, on Windows and Android. Sign in with Google, and lock the backup with a password if you like. Windows can also delete a backup from the Drive list."),
        ("03:40", "Release", "These changes are in Android 1.6.0 and Windows 1.0.10, which go to the stores after testing."),
        ("03:30", "New", "Rates including or excluding GST. Set the default for the company in Settings, change it for one bill in the Rates are box, or choose it for a single line. With including GST the rate is the final price and the tax is taken out of it. With excluding GST the tax is added on top. A saved bill keeps its own choice."),
        ("03:30", "New", "On Windows, click the MRP of a bill line and pick Excl. GST or Incl. GST for that line. On Android, use Rate is in the line form. The line shows its GST under the amount, and an item with 0 percent GST needs no choice."),
        ("03:10", "Change", "On an including GST bill the Subtotal shows the value of goods before discount, so Subtotal less Discount plus GST gives the Total, the same way other billing software shows it."),
        ("03:20", "New", "Help explains rates including or excluding GST with three worked examples, including a bill discount and a bill with one line of each kind."),
        ("02:40", "New", "Settings are grouped into Invoice settings, Item settings and Sales team and delivery menus. Windows searches every setting and feature from Ctrl+K, and Android from a search box on the More tab, with the match highlighted and the way to reach it shown."),
        ("02:25", "New", "Bill amount setting: choose whether the Amount of a bill line shows rate times quantity, after all discounts, net taxable or net amount with tax."),
        ("02:15", "New", "Bill lines show the batch, expiry with days left, MRP and the GST of the line. Bills, details and prints show the total items and total quantity, and the line form shows the deal percent of a free quantity."),
        ("01:55", "New", "Rate check: a warning when a sale rate is below the purchase rate or a batch rate is below the cost, with a setting to stop such a sale. The warnings stay in view while you scroll the line form."),
        ("01:55", "New", "Optional manufacturing date on batches, switched on in Batch settings. It is asked on a purchase line, in the opening batch of an item and in stock adjustment, and it can never be after the expiry date."),
        ("01:35", "New", "Rate-B to Rate-F can be kept for each batch on a purchase. A sale on that price list picks the rate of the batch it sells from."),
        ("01:00", "Change", "Purchase bill: the supplier invoice number sits beside the date, the place of supply is hidden when the supplier's state is known, and on Windows the bill discount is a row in the Subtotal card. The due date is filled from the credit days of the party."),
        ("00:35", "Change", "Item form: the unit and alternate units sit next to the item name. Print name and Store, which did nothing, are removed."),
        ("00:10", "Change", "The ledger colour shows in the ledger list and the party note shows on the bill in that colour. The attachment size limit is one setting for the whole app."),
    ]),
    ("22 Dec 2026", [
        ("23:50", "New", "Documents setting for the largest file you can attach to a ledger, 5 MB by default."),
        ("23:30", "New", "Discount master: company discounts for every party, for a group or for one party. A ledger can also carry a Bill discount and Item discount 1, 2 and 3 that apply on sale lines."),
        ("23:00", "New", "Salesman, Transport, Route and Area masters. A ledger keeps a default salesman, transport, route and area, and each can be added from the ledger form without leaving it. The salesman shows on the sale bill and the transport on the e-way bill."),
        ("21:40", "New", "Bill discount: a default percent for a party, taken on sale and purchase bills before tax across the lines."),
        ("21:00", "Change", "Mail to opens filled with the ledger name and follows it until you change it. It is used in reports, statements, prints and bill lists."),
        ("20:50", "New", "Retail and wholesale in one company: each sales type has its own bill series and price list, and the price list is saved with the bill."),
        ("20:40", "New", "Ledger code with a check that it is unique, and search by code in the ledger list and in party pickers."),
        ("20:35", "Change", "Ledger form: GSTIN comes first with PAN beside it, and PAN and the GST heading fill from the GSTIN. Every ledger and item field shows for every type of business, and unused tabs and fields were removed."),
        ("20:10", "New", "Windows now has Schemes, Sales types and TDS and TCS screens in Settings, to add, modify and delete them with the keyboard. The scheme price level is chosen from a list, Rate-A to Rate-F, on Windows and Android."),
        ("20:10", "New", "Check for updates on the first screen of Windows and Android, so the app can be updated before a business is set up or connected. Windows also shows it when the Main PC is not reachable."),
        ("20:10", "Change", "A scheme counts the quantity in the unit chosen on the bill line, and the free quantity is in the same unit. Stock comes off in the main unit."),
        ("02:15", "Release", "These changes are in Android 1.5.0 and Windows 1.0.9, which go to the stores after testing."),
        ("02:10", "New", "Bundles: make a kit or combo from several items, give it a fixed price or the sum of its parts, and sell it on a bill. Stock comes off every item inside the bundle. A bundle already used in a bill cannot be deleted, only marked inactive."),
        ("02:10", "New", "Price list on sale bills: every ledger keeps its default price list, and you can pick another one for a single bill. The lines follow the list you choose. New bills start from the ledger default again."),
        ("02:10", "New", "Three more price levels, Rate-D, Rate-E and Rate-F, on items and in the ledger price list."),
        ("02:10", "New", "Multi unit billing: sell in strips, boxes or cartons and set a default unit for sale and for purchase on each item. Sell 2 strips and 3 tablets together in one line, typed as 2+3 on Windows or entered as Plus loose on Android."),
        ("02:10", "New", "Each pack unit of an item can have its own sale and purchase rate, so a box need not be exactly the piece rate times the pack size."),
        ("02:10", "Change", "The Stock summary report shows an In packs column such as 9 STRIP 4 TAB, and a printed invoice shows the quantity and rate in the main unit under a line sold in a pack unit."),
        ("02:10", "Safety", "An item that is not allowed to be sold in parts now refuses a bill with a half quantity. Changing the pack size of an item already used in bills asks you to confirm first, and old bills keep the pack size they were made with."),
        ("02:05", "New", "Purchase challan: stock comes in when the challan is made, and the bill made from it does not add the stock a second time."),
        ("02:05", "New", "Item company master with address, several emails and several phones. Pick the company in the item. Call or email a company from its card, and see company-wise expiry returns, reorder and stock."),
        ("02:05", "New", "Restore a backup from the first screen of a new PC or phone. A backup of a company that is already in the app can be imported as a separate copy."),
        ("02:05", "New", "Schedule drugs: a setting decides whether narcotic items can be billed without a doctor name, and it is off by default. Another setting shows a schedule badge on bill items."),
        ("02:05", "New", "Item weight with 4 decimals, and the colour chosen for an item now tints it in the item list."),
        ("02:05", "Change", "The ledger GST heading follows the GSTIN state, and the ledger statement prints the ledger details with a Mail to name."),
        ("02:00", "New", "Android asks for a rating after 10 days with a card on Home. Rate opens the Google Play rating sheet, Maybe later waits 30 days and No thanks stops it. Rate Digibook stays in More."),
        ("02:00", "Fix", "A phone connected to the Main PC now locks as soon as you return to the app after leaving it, and stays locked until the Main PC confirms."),
        ("02:00", "Fix", "On a second PC connected to the Main PC, the PIN now signs you in as soon as it is typed, like on the Main PC."),
    ]),
    ("21 Dec 2026", [
        ("12:42", "New", "Bill tags on Windows and Android with collection: record how much of each tagged bill is collected, an optional receipt is made for it in the same step, and fully collected bills show Collected and move to the bottom."),
        ("12:42", "Safety", "A collection can no longer be more than the bill, a wrong amount can be corrected, and saving the tag never drops collected bills."),
        ("12:42", "Fix", "The item register lists the oldest entry first with the opening stock on top, so the balance reads in order."),
        ("12:42", "New", "Space opens and closes the calendar in a date field on Windows."),
    ]),
    ("19 Dec 2026", [
        ("15:06", "New", "Prescription card on the sale form with doctor, patient and prescription number. A warning shows when it is empty, and a ledger can be blocked from scheduled drugs."),
        ("15:06", "Change", "Every list shows the newest entry first, and the word Edit is now Modify across the app."),
        ("15:06", "New", "Audit log on Windows opens a detail card with old and new values side by side."),
        ("15:06", "Fix", "Changing the unit on a saved bill line converts the rate, and a purchase cannot be deleted or cut when its batch stock is already sold."),
        ("15:06", "Change", "On the same date a ledger statement lists bills before payments and receipts."),
    ]),
    ("18 Dec 2026", [
        ("16:54", "New", "Ledger groups open to show their ledgers, with a net balance and group totals."),
        ("16:54", "New", "Item category and packing are searchable lists. Type a new one and it is kept for next time."),
        ("16:54", "New", "A read-only Details card on every ledger and item."),
        ("16:54", "Fix", "A typed document number that is already used now shows a clear message."),
    ]),
    ("17 Dec 2026", [
        ("19:10", "New", "A new Plans page shows the Windows plan prices: Single is 1,199 rupees a year or 199 a month, and Multi is 2,499 a year or 299 a month. It also says that the Microsoft Store may add taxes, and that prices may change."),
        ("19:10", "New", "A clear data declaration in the Terms of use: Digibook does not collect your business data, so you keep your own backups and are responsible for the data on your devices."),
        ("18:05", "New", "A new PC or phone now asks on the first screen: Set up a new business, or Connect to my Main PC. Connecting no longer needs a company on the second device first."),
        ("18:05", "New", "The Connect screen looks for your Main PC on the shop Wi-Fi by itself. Pick it or type the address, enter the 6-digit code, and the device opens the Main PC data."),
        ("18:05", "Change", "On Windows, Settings now sits in the top bar after Reports, with Help and About as their own menus. Help holds the Help center and Keyboard shortcuts. About holds Check for updates, Rate this app and App info."),
        ("18:05", "New", "When the window is narrow, the top bar items that do not fit fold into a ... menu. Hover it to see them, and hover Help or About to open their menus beside it."),
        ("18:05", "Change", "A larger search box in the top bar that shows what you can search for, and a larger blue notification bell."),
        ("18:05", "Change", "A cleaner About card with the app icon and version, and a soft wave across the tagline when Digibook starts."),
        ("18:05", "Change", "Subscribe buttons in Settings now open the matching Single or Multi plan page in the Microsoft Store, yearly or monthly."),
        ("18:05", "Fix", "Help topics now point to the new places for Help, About and connecting a second device."),
    ]),
    ("15 Dec 2026", [
        ("13:56", "Change", "Digibook is free until 30 April 2027 on Windows and Android, with every feature. Windows then needs a Microsoft Store subscription to add or change entries, and Android shows ads unless you subscribe."),
        ("13:56", "New", "Help center on Windows (Shift+F1) and Android (More, then Help): search, popular questions and step by step guides for every feature."),
        ("13:56", "New", "Check for updates shows the installed version and opens the store's updates page. Rate Digibook opens the store page where you can leave a review."),
        ("13:56", "Change", "On Windows the company badge now stays in the bottom strip. Hover it or press Ctrl+J to open the company card."),
    ]),
    ("11 Dec 2026", [
        ("18:34", "New", "Print choices on Windows and Android: pick A4 or A5 paper, or a 58 mm or 80 mm receipt roll, and a design. Digibook remembers the choice for each kind of document."),
        ("18:34", "New", "On Windows, the print window lists your printers, shows a live preview, and can also save the page as a PDF. Ctrl+P opens it."),
        ("18:34", "New", "Forgot PIN: an Owner makes a 16 character recovery key once in Settings. On the lock screen, Forgot PIN with that key sets a new PIN, and a fresh key is issued right away."),
        ("18:34", "Safety", "After 5 wrong PINs in a row, Digibook waits 30 seconds before the next try. The wait doubles each time, up to 15 minutes, and a right PIN clears it."),
        ("18:34", "New", "The PIN screen signs you in as soon as the PIN is typed, with moving dots on the button. If the PIN is wrong you can try again by hand."),
        ("18:34", "New", "A new frosted lock screen shows your company logo over a soft blur of the Digibook mark."),
        ("18:34", "New", "Windows locks itself after you stop using it, 10 minutes by default, and also when Windows locks or the PC sleeps. Ctrl+L locks at once. The screen and anything half typed stay as they were."),
        ("18:34", "New", "On Android, the app asks for the PIN again when you come back to it after leaving it for a few seconds. Sharing a file does not lock it."),
        ("18:34", "New", "Financial year settings: choose whether customer and supplier balances, cash and bank, stock value and GST carry into the next year. All are on by default."),
        ("18:34", "New", "Home shows a Finish setting up card with your business, ledgers, items and first sale, and it can collapse to one line."),
        ("18:34", "Change", "Settings is now its own page with a list of sections on the side. Sign out is an icon at the top right of the company card."),
        ("18:34", "Fix", "Home spacing no longer squashes the cards, and the company badge no longer hides text behind it."),
    ]),
    ("10 Dec 2026", [
        ("09:45", "New", "Connect the Android app to your shop's Main PC over Wi-Fi. Pair once with a six-digit code, then your ledgers, bills and reports are the Main PC's data."),
        ("09:45", "New", "Make a bill on the phone and see it on the PC, or the other way round. The phone refreshes by itself when the PC changes."),
        ("09:45", "New", "Find Main PC looks for your PC on the Wi-Fi, or type its address. A small badge shows Main PC or Offline, and the app reconnects when the Wi-Fi returns."),
        ("09:45", "Safety", "While connected, the phone's own data is not changed or merged. Disconnect and you are back on the data stored on the phone."),
        ("09:45", "Change", "Privacy policy and terms now explain how the phone connects to the Main PC and what stays on the phone."),
    ]),
    ("9 Dec 2026", [
        ("17:00", "Release", "Digibook for Windows is available on the Microsoft Store, with a 3 month free trial."),
        ("17:00", "New", "The Windows app shows no ads, works offline and keeps your data on your PC."),
        ("17:00", "New", "Use up to 3 PCs on one shop network: a Main PC holds the data and other PCs connect to it with a pairing code."),
        ("17:00", "Change", "Privacy policy and terms now cover the Windows app, the trial, the plans and read-only mode."),
        ("11:04", "New", "Calendar date picker on every date field, with Today and Clear. A wrong date such as 31-02-2026 now shows a message instead of being dropped."),
        ("11:01", "Fix", "Number fields no longer show a stuck 0. The zero is hidden and clears the moment you tap the field."),
        ("11:00", "New", "A clear button appears inside whichever field you tap, across the whole app."),
        ("10:56", "New", "Discount can be entered as a percentage or as an amount in a bill line, and the two stay in step."),
        ("10:54", "New", "Print or export a ledger statement as PDF, Excel or CSV for the period you pick."),
        ("10:54", "Fix", "The This month and This year filters on a ledger now really filter the entries."),
        ("10:53", "New", "Batch wise MRP and sale rate are entered at purchase, and the batch sale rate fills in when you pick that batch in a sale."),
        ("10:48", "New", "Tap any entry in a ledger to open its bill or voucher, and edit, print or delete it from there."),
        ("10:43", "New", "A near expiry or expired batch now shows a warning when you enter it in a purchase."),
        ("10:40", "Safety", "Added a check that editing one ledger never hides another."),
        ("10:37", "New", "Press and hold a company to edit its business details."),
        ("10:31", "New", "App update check on launch and from More, with a progress card while the update downloads."),
        ("10:24", "Change", "New app icon: a white D with a green dot on navy."),
    ]),
    ("8 Dec 2026", [
        ("19:22", "Release", "Play Store build signing is set up, so the first release bundle can be produced."),
        ("18:06", "Fix", "Android navigation bar is now hidden while the splash screen shows, and returns when the app opens."),
        ("18:01", "Safety", "Restoring a backup from a much older app version is now refused, so old data can never corrupt a company."),
        ("17:56", "New", "Item register in the Marg style: bill no, date, particulars, receive, issue and running balance, with a summary and PDF export."),
        ("17:56", "Fix", "Android navigation bar now matches the app background colour."),
        ("17:43", "Change", "Debit and credit wording everywhere: opening debit and credit columns, debit and credit balance reports, notifications."),
        ("17:39", "Change", "Parties and ledgers are now one ledger model, so a party is simply a ledger and nothing is duplicated."),
        ("17:23", "Fix", "Ledger group is chosen once, inside the create form."),
        ("17:19", "New", "Tap an item to open its statement."),
        ("17:05", "New", "Soft green edge glow while swiping."),
        ("17:02", "New", "Swipe between tabs and swipe right to go back."),
        ("17:01", "New", "Tap a ledger or party to open its statement."),
        ("16:59", "Fix", "Sharing of exported files fixed, every ledger now shows in the Ledgers tab, and save errors appear above the button."),
        ("16:29", "Fix", "Every input shows a helpful placeholder, and the app uses a calm off-white background."),
        ("15:41", "Release", "First full Digibook mobile build with the complete billing, stock, ledger and report flows."),
    ]),
]

PENDING = [
    ("Store updates with the latest changes", "In progress", "info", "Windows 1.0.18 and Android 1.10.0 carry the changes since 17 Dec and are being tested before they go to the stores."),
    ("Dot matrix and label printers", "Planned", "warn", "Printing straight to dot matrix, barcode label and receipt printers in their own commands is being built. Today Windows prints through the printer driver."),
    ("Windows subscription plans", "In progress", "info", "Single and Multi PC plans, yearly and monthly, are set up in the Microsoft Store and are being tested. The free period runs until 30 April 2027."),
    ("Play Store internal testing", "In progress", "info", "Signing is ready. The first release bundle is being uploaded for testers."),
    ("Subscription plans in Play Console", "Planned", "warn", "Plans and prices need to be created before paid access can start."),
    ("Live ad units", "Planned", "warn", "Test ads are used today. Real ad units are added before public release."),
    ("Check on more phones", "Planned", "warn", "Navigation bar hiding, the new calendar and the in-app update card need a check on more Android versions and brands."),
    ("Website contact form", "Planned", "warn", "Early access requests are collected by email while we invite shops one by one."),
]

ROADMAP = [
    ("Now", "Get it into testers' hands", [
        "Internal testing release on the Play Store",
        "Fix what the first testers find",
        "Subscription and billing setup",
    ]),
    ("Next", "Early access to shops", [
        "Closed testing with chemists and distributors from the early access list",
        "Faster entry for repeat bills and common reports",
        "Public launch on the Play Store",
    ]),
    ("Later", "Beyond the phone", [
        "Mobile add-on plan in the Microsoft Store for phones that connect to the Windows app",
        "More GST filing helpers",
        "More reports, guided by what shops ask us for",
    ]),
]

KIND = {"New": "info", "Fix": "ok", "Change": "info", "Safety": "warn", "Release": "ok"}


def fixed_html():
    out = []
    for day, items in FIXED:
        rows = "".join(
            f'<li><time>{t} IST</time><span class="pill {KIND[k]}">{k}</span><p>{html.escape(x)}</p></li>'
            for t, k, x in items
        )
        out.append(f'<div class="log-day"><h3>{day}<small>{len(items)} updates</small></h3><ul class="log">{rows}</ul></div>')
    return "".join(out)


def pending_html():
    return "".join(
        f'<li><div><b>{html.escape(a)}</b><p>{html.escape(d)}</p></div><span class="pill {c}">{s}</span></li>'
        for a, s, c, d in PENDING
    )


def road_html():
    return "".join(
        f'<div class="road"><span class="road-tag">{t}</span><h3>{h}</h3><ul>{"".join(f"<li>{html.escape(i)}</li>" for i in items)}</ul></div>'
        for t, h, items in ROADMAP
    )


def summary_html():
    fixed = sum(len(i) for _, i in FIXED)
    cells = [(a, b, c) for a, b, c in SUMMARY] + [
        ("Shipped", str(fixed), "Updates listed below"),
        ("Roadmap", str(len(PENDING)), "Items on the list"),
    ]
    def chip(url, icon, small, big):
        go = '<span class="pstore-go" aria-hidden="true">&rarr;</span>' if url else ''
        inner = f'<span class="pstore-i"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></span><span class="pstore-t"><small>{small}</small>{big}</span>{go}'
        if url:
            return f'<a class="pstore" href="{url}" rel="noopener">{inner}</a>'
        return f'<span class="pstore">{inner}</span>'
    phone = '<rect x="7" y="2.5" width="10" height="19" rx="2.4"/><path d="M10.5 18.5h3"/>'
    pc = '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M8.5 20h7M12 16.5V20"/>'
    chips = '<div class="pstores">' + chip(PLAY_URL, phone, "Android phones", "Google Play") + chip(MS_URL, pc, "Windows PCs", "Microsoft Store") + '</div>'
    first = f'<div class="stat-pstores"><div class="stat-pstores-t"><span>Platform</span><small>Android on your phone, Windows at your counter.</small></div>{chips}</div>'
    rest = "".join(f'<div><span>{a}</span><b>{b}</b><small>{c}</small></div>' for a, b, c in cells[1:])
    return first + rest


body = f'''<section class="hero" style="padding-bottom:40px"><div class="wrap" style="grid-template-columns:1fr"><div class="hero-copy">
  <h1 style="font-size:clamp(38px,5.5vw,64px)">What's new</h1>
  <p class="lead">What we fixed, what is on the roadmap and where Digibook is going. Every entry has its date and time.</p>
  <p class="hero-note">Last updated {UPDATED}</p>
</div></div></section>
<section class="sec" style="padding-top:8px"><div class="wrap">
  <div class="stat-row">{summary_html()}</div>
</div></section>
<section class="sec tint" id="fixed"><div class="wrap">
  <div class="sec-head"><h2>What we fixed and added</h2><p class="lead">Newest first.</p></div>
  {fixed_html()}
</div></section>
<section class="sec" id="pending"><div class="wrap">
  <div class="sec-head"><h2>Roadmap</h2><p class="lead">The work still open before a public release.</p></div>
  <ul class="todo">{pending_html()}</ul>
</div></section>
<section class="sec tint" id="roadmap"><div class="wrap">
  <div class="sec-head"><h2>Release plan</h2><p class="lead">The order we plan to work in. Dates are announced here once they are firm.</p></div>
  <div class="roads">{road_html()}</div>
</div></section>
<section class="sec cta"><div class="wrap">
  <div><h2>Want something on this list?</h2><p>Tell us what your shop needs. Requests from early access shops move up the roadmap.</p></div>
  <a class="btn" href="contact.html" data-demo>Get early access</a>
</div></section>'''

src = (ROOT / "features.html").read_text()
main = re.search(r"<main>.*?</main>", src, re.S)
page = src.replace(main.group(0), "<main>\n" + body + "\n</main>")
page = page.replace("<title>Features | Digibook</title>", "<title>What's new | Digibook</title>")
desc_old = re.search(r'<meta name="description" content="[^"]*">', page).group(0)
desc = "Date and time wise list of what Digibook fixed and what is on our roadmap."
page = page.replace(desc_old, f'<meta name="description" content="{desc}">')
page = page.replace('content="Features | Digibook"', 'content="What\'s new | Digibook"')
page = re.sub(r'content="Billing, GST[^"]*"', f'content="{desc}"', page)
page = page.replace(SITE + "features.html", SITE + "status.html")
page = page.replace('<a href="features.html" aria-current="page">Features</a>', '<a href="features.html">Features</a>')
page = page.replace('<a href="status.html">What\'s new</a>', '<a href="status.html" aria-current="page">What\'s new</a>')
(ROOT / "status.html").write_text(page)
