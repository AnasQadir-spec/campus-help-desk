# Help Desk Report
Name: Anas Qadir Khan
Roll no: 593166

## 1. My design and why
I made one simple page with a small stylesheet. The steps are numbered so students can report a problem easily. There is no login or form, so it does not collect personal data.

For the backup estimator I reused my program from a previous lab and added a low-space warning.

## 2. 200 and 404 requests
![200 request](screenshot_200.png)
![404 request](screenshot_404.png)

200 means the file was found. I got the 404 by opening missing.png, which does not exist. The server is not down, because it was the server that replied with "not found".

## 3. Data cleaning and query results
| Problem | What I did |
|---|---|
| Extra spaces in "desktop" | Removed them |
| Different capital letters | Made them all look the same, like Laptop |
| D203 was there twice | Kept one, because it was the same device |
| D203 had a missing status | Used "Repair" from its other row |

| Question | Result |
|---|---|
| Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| Which devices are spare? | D205 Router (Store) |
| How many of each type? | Laptop 2, Desktop 2, Printer 1, Router 1 |

## 4. Test cases
I wrote these predictions before re-running the tests, after an earlier first run.

| Test | Input (files; storage; speed) | Predicted | Actual |
|---|---|---|---|
| 1 | 100 and 200 MB; 1 GB; 10 Mbps | Will work fine | 300 MB, 240 s, fits |
| 2 | -5 MB, then 50 MB; 1 GB; 10 Mbps | Will reject -5 and ask again | -5 rejected; 50 MB, 40 s, fits |
| 3 | 500 and 500 MB; 1 GB; 10 Mbps | Will show a low space warning | 1000 MB, 800 s, fits, low space warning |

![Normal test](test_normal.png)
![Invalid input test](test_invalid.png)
![Low space warning](test_warning.png)

## 5. Cloud and virtual machine plan
| What | Where | Service type |
|---|---|---|
| Main copy of the records | Lab computer | not hosted |
| Backup copy of the records | Google Drive | SaaS |
| Code | GitHub | SaaS |
| Trying Linux tools | Virtual machine on the lab computer (VirtualBox) | not hosted |

| Risk | How to reduce it |
|---|---|
| Wrong person sees the file | Share view-only and remove access after |
| Someone gets into the account | Strong password and two-step verification |
| Backup gets old | Update it regularly |

I shared devices_clean.csv (fake data) as view-only with a classmate, then removed the access.

![Shared as viewer](share_viewer.png)
![Access removed](share_removed.png)

## 6. A problem I faced
I typed queries.ssql instead of queries.sql, so Git did not add any of the files in that command. I added the CSV files and database again in a new commit. My warning code also did not get committed the first time, so I checked the file and committed it again.

Next time I would run git status before each commit. I would also make the program handle letters typed by mistake, because now it crashes.
