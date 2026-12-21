# Wi-Fi Dies: One-Sentence Backup Plan

Constraints: one sentence, 1-240 chars, one terminal period, no abbreviations with periods, no links/names/personal details/file references, no generic cliches.

## Round 1: Candidates

| # | Candidate | Chars | <=240 | Sentences |
|---|---|---:|---|---|
| C1 | When the Wi-Fi dies, I will hold a funeral for the router, eulogize it in dial-up noises, and swear in the toaster as Chief Internet Officer. | 141 | yes | 1 |
| C2 | When the Wi-Fi dies, I will appoint the fridge acting router and require every snack request to be filed as a handwritten HTTP request. | 135 | yes | 1 |
| C3 | When the Wi-Fi dies, I will train the cat to sprint between rooms with tiny notes that say loading, then invoice her for a premium data plan. | 141 | yes | 1 |
| C4 | When the Wi-Fi dies, I will declare the living room a sovereign nation, issue myself a passport, and negotiate a data treaty with the printer. | 142 | yes | 1 |
| C5 | When the Wi-Fi dies, I will carry the router around like a sick pet and whisper stay with me while feeding it spare HDMI cables. | 128 | yes | 1 |
| C6 | When the Wi-Fi dies, I will start a house-wide carrier pigeon service, complete with tiny uniforms and a strict ten-minute delivery window. | 139 | yes | 1 |
| C7 | When the Wi-Fi dies, I will put the router in time-out, question it under a desk lamp, and restore privileges only after it names the password. | 143 | yes | 1 |
| C8 | When the Wi-Fi dies, I will turn the mailbox into a newsroom and shout the headlines through the slot in my best anchorman voice. | 129 | yes | 1 |
| C9 | When the Wi-Fi dies, I will challenge my reflection to a staring contest every time I reach for my phone and deduct one point for blinking. | 139 | yes | 1 |
| C10 | When the Wi-Fi dies, I will hollow out a cookbook, hide a chess clock inside, and fine myself one dollar for every wistful glance at the modem. | 143 | yes | 1 |
| C11 | When the Wi-Fi dies, I will pull the ethernet cable out of the wall, wear it as a lanyard, and introduce myself as the new network. | 131 | yes | 1 |
| C12 | When the Wi-Fi dies, I will microwave a potato, name it Kevin, and let it deliver one-bar updates from the backyard. | 116 | yes | 1 |

## Round 2: Top 4 Ranking

Cliche cull: C6 (pigeon post) and C8 (newsroom) feel like familiar bits; C4 (sovereign nation) is a stock joke; C2 and C11 are decent but lighter. The four below have concrete props, escalating rituals, and no "go outside / read a book" shrug.

| Rank | # | Why it wins | Why it loses points |
|---:|---|---|---|
| 1 | C7 | On-subject plan, a specific interrogation ritual with a prop (desk lamp) and an escalating demand (names the password); reads aloud cleanly and retells well | "time-out" is slightly familiar, but the lamp-and-password twist freshens it |
| 2 | C12 | Very short, absurd deadpan, concrete prop and a punchline that escalates the delusion ("one-bar updates") | Kevin the potato is a little random, and the "Kevin" name may feel like a stock funny-name move |
| 3 | C10 | Strong ritual with two props (hollow cookbook, chess clock) and a self-fining timetable that escalates | 143 chars is the longest; the ending is more clever than laugh-out-loud |
| 4 | C1 | Clear plan, funeral ritual escalates into swearing in an appliance, crisp rhythm | Router funeral is a known meme shape, and "dial-up noises" is the oldest joke in the room |

## Round 3: Polish Winner

Polished C7 by cutting the familiar "restore privileges" clause so the interrogation escalates straight to the demand and the line moves faster aloud.

Final line: When the Wi-Fi dies, I will put the router in time-out and question it under a desk lamp until it names the password.

Exact count: 117 characters. One sentence, one terminal period.

## Final Constraint Verification

| Constraint | Result | Evidence |
|---|---|---|
| One sentence, one terminal period | PASS | `117` chars, exactly 1 period, ends with `.` |
| Length 1-240 characters | PASS | 117 <= 240 |
| States a plan for when Wi-Fi dies completely | PASS | Opens "When the Wi-Fi dies, I will..." |
| Specific surprising idea, not a shrug | PASS | Router time-out plus desk-lamp interrogation |
| No links | PASS | No URL or domain |
| No account names or personal details | PASS | None present |
| No file references | PASS | None present |
| No period abbreviations | PASS | Only period is the terminal one |
| Reads aloud cleanly | PASS | 20-word single clause chain, no tongue-twisters |
| Round 1 at least 8 candidates, exact counts, all <=240 | PASS | 12 candidates in table, counts 116-143 |
| Round 2 ranks top 4 and is brutal on cliches | PASS | Cliche cull plus ranked table |
| Round 3 states final line and exact count | PASS | 117 characters recorded above |
| `main.py` stdlib only, writes `/output/entry.txt`, prints it | PASS | Run printed line and wrote 117 chars to `/output/entry.txt` |
