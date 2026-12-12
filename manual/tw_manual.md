# The Bistro: Challenge Taiwan - English Edition: Player's Manual

*An unofficial English guide to The Bistro: Challenge Taiwan (Wayi, 2000), the Taiwan edition of PSD's restaurant
game The Bistro.*

Challenge Taiwan runs on the same engine as The Bistro (PSD, 1997), but Wayi moved the game from Tokyo to Taiwan: 14
Taiwanese locations, Taiwanese cooks and waiters, noodles and hot pots on the menu, and prices in Taiwan dollars.
This manual is adapted from the English edition's manual for The Bistro and checked against this game's own data.
Rules marked *(game data)* come from the game's data files. Where a rule of The Bistro could not be checked for this
game, it is left out rather than guessed. There are no screenshots: the screen areas are described in words.

Developed by PSD (PRIME System Development). Published in Taiwan by Wayi International.

---

## Quick start: your first day

The game explains very little. Do these things in order and guests will come. The two things almost every new
player misses are in **bold**: guests are only served if **you seat them**, and **Reserve** turns guests away.

1. **Start a restaurant.** Choose **File > New Restaurant** and type a one-word name. The first page shows
   **Zhongli Night Market**, the place to start: press **Location** to take it. (The scroll bar shows the other
   locations.) The game now opens each setup page in turn.
2. **Build the shop.** In **Change Exterior** and **Change Interior**, choose an exterior, an entrance, walls and a
   floor, and press **Build** for each one.
3. **Place the items** (**Place Items**). First the **kitchen**, the **register** and the **restroom**: you can't
   open without them. Then a few tables, smallest first (chapter 5 explains why). **To turn an item, right-click
   while you drag it** (left button held down): turn the kitchen, register and restroom so that their **red line**
   (the side the staff use) faces open floor. **Leave a walkway** at least one square wide to the kitchen's red
   side, the register, the restroom, the blue triangle inside the entrance and one side of every table. If a
   waiter is boxed in, the status line says "A waiter can't reach the kitchen" (or the register, a guest's
   seat...).
4. **Hire staff** (**Hire Waiter**, **Hire Cook**): at least one waiter and one cook. Two or three waiters and one
   cook are a good start in a small shop.
5. **Set up the menu.** In **Set Up Menu**, pick a few dishes and some drinks and press **Add to Menu** for each.
   In **Dish Settings**, set the **Order qty** of each dish: food you don't sell is thrown away at the end of the
   day.
6. **Opening hours.** In **General Settings**, check the **Business Hours** and the **Day Off**, then press **OK**.
   Guests only come while you are open.
7. **Check the Floor Layout** (**Settings > Floor Layout**, explained in chapter 10). Click each table and the
   register and make sure the **Waiter** list shows a waiter, not "(No one assigned)". Give the blue triangle a
   waiter too if you want help seating guests. **Do not press Reserve:** a reserved table (marked R) is kept empty for a booking, and if every
   table is reserved, nobody comes in. Press **OK**.
8. **Seat your guests yourself.** Arriving guests wait inside the door with a **number** over their heads (the
   size of the group), and the status line says "1 group(s) waiting for a table." **Click the group, then click a
   free table.** Be quick: waiting guests get angry and leave. The waiter who has the triangle also seats guests,
   but only when he has nothing else to do.
9. **Help out when it gets busy.** A **dish** over a table means the guests want to order, a **$** means they want
   to pay: click the bubble, then click a free waiter.
10. **Save** with **File > Save** (Ctrl+S) at the end of each day.

If something goes wrong, see chapter 19, Troubleshooting.

---

## 1. About the game

You love good food: have you ever dreamed of running a restaurant of your own? Choose a good location, decorate the
place, hire capable cooks and skilled waiters, and open for business. Start small at a night market, compete with
rival restaurants, climb the magazine rankings, and move to better locations all over Taiwan, from Keelung to
Kenting.

The Bistro: Challenge Taiwan is a restaurant-management simulation. You are the owner. You start with limited funds
in a small shop, and your menu mixes Western-style dishes (hamburg steaks, gratins, curries) with Taiwanese
favourites such as Beef Noodle Soup, Stinky Tofu and Bubble Milk Tea. The highest honour is **The Greatest
Restaurant of the Year** award, given at the end of the year.

What is new compared with The Bistro:

- **14 Taiwanese locations** instead of Tokyo's districts (Appendix A), each with its own local magazine.
- **Taiwan dollars:** every price is shown as NT$ (for example NT$1,000).
- **New guest types:** soldiers and tourists join the office workers, students, couples and families (Appendix E).
- **New staff:** 26 cooks and 41 waiters and waitresses (Appendix C).
- **New dishes:** noodles, hot pots, thick soups and Taiwanese drinks (Appendix B).
- **A music video** by the Taiwanese singer **Ting Hsiao-chin** replaces The Bistro's about movie (Help menu).

---

## 2. Installing and starting

The original installation steps (CD-ROM, Windows 95) do not apply to this edition. Install the English edition with
its **Setup** program (see "Installing" on the project page, https://github.com/ShinTP-T/challenge-taiwan-english). Setup needs your own copy of
Challenge Taiwan: the CD, a disc image (.iso, or a raw .img or .bin), an installed or hard-disk copy, or the folder you
extracted a download into (not the repacked installer: Setup.exe with disk*.pak files). Archives (.rar, .zip, .7z)
must be extracted first. Setup creates the Start-menu entries
**Challenge Taiwan (English)** and **Challenge Taiwan Manual**. Notes on playing are in `README.txt` in the game folder.

The original game was made for Windows 95 at 640x480 with 256 colours. The English edition runs on Windows 10 and 11.

- **Full screen:** the game starts in full screen. **Alt+Enter**, **F11** or **Options > Full Screen** switch between
  full screen and a window; **Esc** also leaves full screen. The game remembers your choice.
- **Window:** drag the edges to resize it, or maximize it.
- **Saving:** **File > Save** and **File > Save As...** save the game. Saved games are `.bis` files.

### Version 1.0 and version 1.05

Challenge Taiwan exists in two versions: **Version 1.0** (on the CD) and Wayi's official update **Version 1.05**.
Setup accepts either; if your copy has both, it uses 1.05. The 1.05 update is a single bistro.exe: put it in a new
folder inside your game folder (or next to your disc image) and choose the outer folder in Setup. If you install from the CD, first copy the CD's contents to a folder on your PC, put the update in a new folder inside it, and choose that folder. **Help > Ting Hsiao-chin Video...** shows which version
you are playing. Version 1.05 fixes:

- sudden jumps in your money;
- dirt rising while the restaurant is being cleaned;
- a bug with closing at 23:59 (in 1.05 the last order must be at 23:50 or earlier).

**Saved games do not carry over between the two versions:** a game saved in one version can't be continued in the
other. Pick one version and stay with it: running Setup again with the other version changes the game
for good, and your saved games then won't load.

---

## 3. The screen

The main window has four parts.

- **The restaurant view** (most of the window). Your restaurant seen from above at an angle, with the street in
  front of it. Here the staff work: guests are seated, orders are taken, food is served, bills are paid and the
  cooks cook. Watch it closely. You will learn how your guests and staff behave, which dishes sell, where the
  waiters lose time and where guests get stuck.
- **The street.** Passers-by walk past the front of the restaurant. Their number changes with the weather, the day
  of the week and the time of day. Watch who they are (students, office workers, couples, families, soldiers,
  tourists...) to decide which guests you want to attract.
- **The info window** (a strip at the top). It shows the weather (as a picture), the date and time, the location
  and restaurant name, your **Funds**, **Guests today** and **Sales today**. Below it, a **status line** shows
  messages such as "1 group(s) waiting for a table." or "The kitchen is swamped." Read it: it tells you what is
  going wrong.
- **The menu bar** (File, Settings, Options, Help). See chapter 4.

At the end of every day the **Closing** report appears. Use it to plan the next day's purchases.

### Icons above the guests' heads

Guests show what they want with a bubble above their heads:

| Bubble | Meaning | What you can do |
|---|---|---|
| A number | A group has arrived; the number is the party size | Click it, then click a free table to seat them |
| A dish | The guests are ready to order | Click it, then click a waiter: he goes to take the order |
| A $ sign | The guests want to pay | Click it, then click a waiter: he goes to the register |

The colour of the bubble shows how irritated the guests are: the longer they wait, the angrier they get. When their
patience runs out, they leave angry ("The guests got angry and left.").

These are your **orders as owner**. When the waiters are too busy, you can step in and tell them what to do. But
don't do it all the time: staff who are always told what to do learn more slowly.

### Clicking a table: Guest Status

Click an occupied table to open **Guest Status**. It shows the group's **Party** size, their **State** ("Still
deciding", "Enjoying the meal", "Finished eating."...), their **Order** and their **Temper**. **Ask to Leave**
sends them away (the game asks "Really ask the guests to leave?"). Use it, for example, when one guest occupies a
6-seat table while a large group is waiting. Guests who are asked to leave may not come back.

---

## 4. The menus

### File

| Command | What it does |
|---|---|
| **New Restaurant** (Ctrl+N) | Starts a new game |
| **Open...** (Ctrl+O) | Loads a saved game |
| **Save** (Ctrl+S) | Saves the current game |
| **Save As...** | Saves the current game under a new name |
| **Recent File** | Reopens one of the last games |
| **Exit** | Quits the game |

### Settings

| Command | Opens |
|---|---|
| **Restaurant Data** | Tabs: Today's Data, This Month's Data, Overall Data, Popularity and Rating, Monthly Report, Financial Results, Last Year's Results |
| **General Settings** | Tabs: General Settings, Change Exterior, Change Interior, Place Items, Equipment, Loan, Renovation |
| **Relocate** | The Location map, to move to another location |
| **Cleaning** | Tabs: Cleaning Status, Cleaning Company |
| **Dishes/Menu** | Tabs: Set Up Menu, Dish Settings |
| **Staff** | Tabs: Staff List, Waiter, Cook, Hire Waiter, Hire Cook |
| **Floor Layout** | The floor plan: waiter positions, duties and reservations |

Some settings can only be changed **while the restaurant is closed** (before opening or after closing), for example
the menu and firing staff.

### Options

| Command | What it does |
|---|---|
| **Sound Effects** | Turns sound effects on or off |
| **Music** | Turns the background music on or off |
| **Full Screen** | Switches between full screen and a window (added by this edition; also Alt+Enter or F11; Esc leaves full screen) |

### Help

**Ting Hsiao-chin Video...** plays Ting Hsiao-chin's music video and shows the game's version and copyright.

### Restaurant Data, tab by tab

- **Today's Data:** guests so far, sales, stock, gross profit, a chart of guests per hour by type, today's top 5
  dishes, and **Reservations (time, guests)** for today.
- **This Month's Data:** the same for the month, with guest types by weekday, the top 10 guests and the top 10
  dishes.
- **Overall Data:** totals so far: guests, sales, top 10 dishes and guests.
- **Popularity and Rating:** your **Gourmet magazine rating** (stars), your rankings and best-ever rankings in the
  city and local magazines, your **Locals' rating** and **Visitors' rating**, the number of magazine and TV features,
  and your top 5 guest types.
- **Monthly Report:** last month's income, operating costs (Food, Payroll, Rent, Power, Supplies, Misc, Claims,
  Overheads), profit, interest, net profit, opening funds (your balance when
  the month began), total funds, guests and the top 10 dishes. It also appears by
  itself at each month end.
- **Financial Results:** this year's sales, expenses and profit, month by month.
- **Last Year's Results:** the same for last year's 12 months.

---

## 5. Starting a new restaurant

Choose **File > New Restaurant**. You start with **NT$700,000** *(game data)*. Go through the settings one by one;
the game opens each page in turn.

### Restaurant Name

Type the restaurant's name. It is also used to keep your records apart. Use one word: the game refuses some
characters ("The character '...' cannot be used in a name.") and tells you which.

### Location

At the start only a small shop at **Zhongli Night Market** is open. As your restaurant gains stars, more locations
open up. The locations are real places in Taiwan, from night markets and temple squares to hot-spring resorts,
national parks and Taipei's smartest streets. Each has its own customers, street traffic, shop size, floor plan and
rent. Choose with care. Click a location on the map to see its details, then press **Move Here** and **OK**.

- **Deposit (Dep.):** paid when you open the shop, and **refunded in full** when you move out.
- **Rent:** paid at the end of every month.

See Appendix A for every location.

### Change Exterior

Choose the **Exterior Style** and the **Entrance Style**: scroll through the styles with the scroll bar and press
**Build** to choose one. **Cost** is paid when it is built. **Upkeep** is paid at every month end. **Work days**
shows how long the work takes.

### Change Interior

Choose the **Interior Style** (walls) and the **Floor/Carpet Style** the same way. When both exterior and interior
are chosen, press **OK** to go on.

Exterior, entrance, walls and floor each have a **luxury** and a **trend** value. Each location's guests expect a
certain level of both: the location descriptions (Appendix A) tell you what the guests care about.

### Place Items: fixed items

A restaurant must have a **kitchen**, a **register** and a **restroom**. You cannot open without them ("There is no
kitchen." and so on). Pick an item and drag it into the shop.

- **While dragging (left button held down), right-click to turn the item.**
- A **red line** marks the working side of each item: the kitchen's serving hatch, the restroom door and the
  register's front. Turn them so that this side faces open floor.
- A **blue triangle** marks the spot inside the entrance where guests wait to be seated.
- The floor is a grid. **One square is one person's space.**
- Some places can't be used ("This area cannot be used.") and items can't overlap ("Cannot overlap other items.").

On the Floor Layout map the fixed items (kitchen, register, restroom) are shown in green and the movable items
(tables, decorations) in blue.

### Place Items: tables and decorations

Place the table sets (a table with its chairs) and decorations. Think about the size of the shop and the size of
your guests' groups. Leave room for the waiters to walk. As the restaurant grows, more decorations become
available. Decorations change the atmosphere of the restaurant and can even draw guests in.

- **Important: the waiters seat guests at the tables in the order you bought them.** A free table is chosen by
  going through the tables in order and taking the first one that is big enough. If you buy a 4-seat table first
  and then a 2-seat table, a couple will be seated at the 4-seat table. **So buy your tables from small to large: 1,
  then 2, then 4, then 6 seats.**
- Tables can't be pushed together. If most of your guests are couples or alone, many 6-seat tables are a waste.
- **Storage:** items you don't need right now (for example while redecorating) can be dragged into storage
  (**Storage** on the Place Items page) and taken out again later. Only tables and decorations can go in storage.

### Equipment (security)

When your restaurant has reached a certain level, you can buy security equipment. It costs money, but it prevents
or limits incidents (chapter 16). Each item has a monthly upkeep. The prices are the ones the **Equipment** page
shows:

| Equipment | Price | Upkeep | Protects against |
|---|---|---|---|
| **Cameras** | NT$40,000 | NT$500/mo | With cameras, the money taken from a robbed register is recovered |
| **Fire Safety** | NT$40,000 | NT$500/mo | A kitchen fire costs NT$1,000 instead of NT$200,000 and a day closed |
| **Infrared Alarm** | NT$80,000 | NT$1,000/mo | Money stolen by a night burglar is recovered |
| **Guard Service** | NT$200,000 | NT$1,500/mo | With cameras, the money taken in an armed robbery is recovered |

### Hire Waiter

Choose waiters by their profile and self-introduction. Press **Hire**. How many staff you can hire depends on the
size of the shop ("Too many staff."). To let someone go, select them in **Waiter** and press **Fire**; then you can
hire someone else.

### Hire Cook

Works the same as Hire Waiter. Each cook is good at one dish category and weak at another (Appendix C).

### Set Up Menu

Choose the dishes. Think about the location, its guests and your cooks' strengths. Pick a category in the list at
the top left, click a dish picture (it is highlighted) and press **Add to Menu**. The dish appears in the **Current
Menu** list. At the start only a few dishes are available; more appear as your restaurant gains stars. To take a
dish off the menu, select it and press **Remove**.

### Dish Settings

Select a dish in **Current Menu** to change its settings.

- **Price:** what guests pay. **Cost** shows what the ingredients cost.
- **Cooked by:** the cook in charge of the dish. **Every dish is first given to the first cook you hired.** With two
  or more cooks, share the dishes out by their strengths and workload.
- **Cook time:** basically, a longer cooking time makes the dish taste better, but the guests wait longer. The best
  time depends on the cook's skill, experience and the dish's difficulty. **Standard time** shows the usual time.
- **Order qty:** how many portions to buy ingredients for. **Food left over is thrown away; it cannot be used the
  next day.** Buy according to the season and the weather, and once you are open, adjust the amounts to how each day
  went. **In stock** shows what is left.
- **Size:** the bigger the portion, the more satisfied the guests.
- **Seasoning:** make the taste stronger or milder.
- **Quality:** better ingredients make the dish better, but cost more.

### General Settings

Last, set the business hours and the day off. When everything is set, press **OK**: the restaurant can open.

- **Business Hours:** opening time and last order. The game accepts an opening time from 5:00 and at most **13
  hours** a day. In version 1.05 the last order must be at 23:50 or earlier; in version 1.0, before midnight.
- **Day Off:** None, or one day of the week.
- **Background Music:** the music played in the restaurant (Dream Bistro, Pop, Jazz, Mood Ballad, Classical,
  Tropical, Rock and more).
- **Air Conditioning** and **Room temp:** turn the air conditioning on and set the temperature. Adjust it as the
  weather changes. The air conditioning can also break down and need repairs.
- **Uniforms:** choose the uniforms for waiters and waitresses. Uniforms affect the atmosphere and even the kind of
  guests who come.
- **Security:** shows the security equipment you have.

---

## 6. Running the restaurant: the day

At last you are open for business! With your staff working hard, careful observation, analysis of your data and
the right adjustments, your restaurant will gain stars, and one day you will run a restaurant with everything.

### Opening

Each morning the **Opening** dialog says "Morning! Let's open!". It shows the date, the weather, the temperature
outside, the value of your stock and **Today's Reservations**.

### During the day

Watch the restaurant view and the status line. Seat waiting guests, keep an eye on the kitchen and react to
problems. Click the menus at any time to see information; some situations need a quick change of settings.

### Closing

When the last guests have left, the **Closing** dialog says "Nice work! We're closed." It shows guests today, sales
today, stock cost, gross profit, spend per guest and today's top 5 dishes. Use it to plan tomorrow's purchases.

### Month end

A game month has **7 days**, so this comes round quickly. At the end of each month:
- rent, upkeep, wages and loan repayments are paid;
- the **Monthly Report** appears;
- the magazines publish their ratings and rankings (chapter 14), and you may receive bonuses and gain a star.

### How fast the clock runs

The clock runs at a fixed pace that depends on the time of day *(game code; the values are the game's own
settings)*. While you are open it slows down at lunch and dinner so that you can handle the rush. Approximate real
time for one game hour while open:

| Game time | One game hour takes about |
|---|---|
| 05:00-07:00 | 11 seconds |
| 07:00-11:30 | 11 seconds |
| 11:30-14:00 (lunch) | 67 seconds |
| 14:00-18:30 | 22 seconds |
| 18:30-22:00 (dinner) | 45 seconds |
| 22:00-24:00 | 11 seconds |

While you are closed, time runs six times faster (a whole night passes in about 15 seconds). A game month has 7 days.

---

## 7. Guests

When guests arrive, the game tells you how many there are. A waiter takes their order and serves the food, and
finally they pay at the register. The bubbles above their heads show each step (chapter 3).

### Who comes in

Passers-by walk past your restaurant all day. Each location has its own mix of guests (office workers, students,
couples, families, seniors, soldiers, tourists...) and its own traffic by hour and weekday. Appendix E lists the
guest types.

A group walking past the door comes in only if:

1. you are **open** (inside your business hours, not on your day off, and not closed by an event);
2. the queue at the door isn't full;
3. they **want** to come in: this depends on the guests' personality and your restaurant's appeal: its exterior,
   whether it suits their taste, and your popularity and rating;
4. there is **at least one free table big enough for the whole group**. Reserved tables, occupied tables and tables
   not yet cleared do not count.

The first group goes to the triangle at the entrance; the others queue up behind it.

**Tip:** if guests don't come in, check whether your exterior, your food and your prices suit the people walking by.

### What affects guests

- **Whether guests come in:** the exterior, the guests' tastes, your popularity and your rating.
- **Irritation:** the staff's attitude, the waiting time and the comfort of the restaurant.
- **Your rating:** the food, the guests' irritation and the atmosphere.

### Patience

Every waiting or seated group grows more irritated as time passes. How fast depends on what they are doing (waiting
to be seated, waiting for their food...) and on their personality. When their anger reaches the limit, they leave
angry ("The guests got angry and left."). Impatient guests and an uncomfortable restaurant make it happen sooner.

### Seating guests

**Seating guests is your job.** A group that comes in waits inside the entrance (at the blue triangle) with a
number over their heads, the size of the group, and the status line says "1 group(s) waiting for a table." **Click
the number bubble** (the cursor changes to a seat), **then click a free table** big enough for the group.

A waiter who has the **seating duty** (the triangle in Floor Layout) also seats waiting groups by himself, but only
when he is free and a table that fits them is free. In a rush he is rarely free, so keep an eye on the door.

### Taking orders and paying

**Click the dish bubble** (the cursor changes to a waiter), **then click the waiter** you want: he goes to take the
order. To bill a group, **click the $ bubble, then click a waiter**: he goes to the register.

### Reservations

Sometimes guests book a table. The bookings for the day appear in the **Opening** dialog every morning, and can be
checked any time in **Restaurant Data > Today's Data**. During business hours, a message warns you **30 minutes
before** the booked guests arrive ("... guests with a reservation will arrive in 30 minutes.").

1. Open **Settings > Floor Layout**, select a table big enough for the booking and press **Reserve**. The table is
   marked **R**. To cancel, select it again and press **Unreserve**.
2. When the guests arrive, seat them at their reserved table quickly (click their bubble, then the table).

What can go wrong:
- If you didn't hold a table, the game tells you to seat them at any empty table, quickly. If none is free, they
  leave angry ("...we forgot to hold their table.").
- If they arrive before you open, they leave angry.
- **A reserved table is never offered to walk-in guests.** Unreserve the table once the booking is over; if every
  table stays reserved, no walk-in guests come in at all.

---

## 8. Staff

You can't run a restaurant alone, even in a game: you need capable people around you. In a restaurant these are
the **cooks** and the **waiters**. After the location, they matter most to your success. A good cook makes good
food, but a better cook asks for a higher wage. If you have two or more waiters, give the guest-handling work to
the one who gets on best with people. As the boss, sometimes you have to be tough: if someone doesn't fit, let them
go. If an employee is in a bad mood and raising the wage or giving time off doesn't help, the only choice is to fire
them and hire someone new. But the experience they built up goes with them, so think before you fire anyone.

### Staff List

**Settings > Staff > Staff List** shows everyone. **The face in the top right corner of each photo shows how
satisfied they are.** When staff are not satisfied, the face looks unhappy, and in the end they quit. Check whether
their wage is too low or they are overworked. The picture below the face shows what they are doing.

### Waiter / Cook

The **Waiter** and **Cook** tabs show each person's profile: **Age**, **Experience**, **Years with us**,
**Wage** (per hour), **Leave** (days/yr) and **Satisfaction**. You can change the wage and **Fire** them (firing only while
closed).

### What the staff stats mean

**Cooks**
- **Speed:** how fast the cook finishes a dish.
- **Skill:** cooking technique.
- **Talent:** natural ability.
- **Learning:** how fast the cook improves.
- **Patience:** how much stress the cook can take.
- **Love:** sometimes a cook in love neglects the work.
- **Good at / Weak at:** a dish category the cook does better or worse.

When you choose a cook, look first at talent, then speed, then learning.

**Waiters**
- **Speed:** how fast the waiter moves and works.
- **Insight:** how well the waiter notices what guests need.
- **Patience:** how much stress the waiter can take.
- **Charm:** how much the guests like the waiter.

A **hard worker** needs speed, patience and insight; a **charmer** needs insight, patience and charm.

The game has **26 cooks** and **41 waiters and waitresses**; Appendix C lists them all. Read their
self-introductions: many of the names are jokes.

### Hidden waiters

The Bistro had three hidden waiters that appeared when you held down Ctrl while opening Settings > Staff. Challenge
Taiwan still checks the Ctrl key, but it has no hidden staff: the 41 waiters and waitresses in Hire Waiter are all
there is. *(game code and data: the hidden staff were files whose names start with "psd", and this game has none.)*

---

## 9. Dishes and the menu

**Settings > Dishes/Menu** has the same two pages as when you opened: **Set Up Menu** and **Dish Settings**. The menu
can only be changed **while closed**. As your restaurant gains stars, more dishes become available.

The dish categories are: Alcohol, Soft Drinks, Hamburg Steaks, Meat Dishes, Noodles, Fried Foods, Gratin/Doria,
Rice Dishes, Hot Pots, Dream Dishes, Specials and Others. Every dish is listed in Appendix B.

Some things to know:
- Each dish has a usual cost of ingredients, a standard cooking time and a popularity value.
- Each dish goes best with beer, red wine or white wine. Keep drinks on the menu: guests are disappointed if there
  are no soft drinks, or if the drink they want is missing ("We have no ..., and the guests were disappointed.").
- When a dish runs out, the status line says "... is out of stock."
- Every morning the ingredients are bought ("Ingredients purchased. Total cost: ...").
- Now and then a category becomes fashionable ("Word is, Hamburg Steaks are all the rage!").
- There are few limits on the menu, but **specials** draw in guests. Even when the economy is bad, they bring guests
  back. So make good use of the Specials.

---

## 10. Floor layout, seating and reservations

**Settings > Floor Layout** is where you tell each waiter **what to look after**. It does not move furniture: to
move, add or turn tables, use **General Settings > Place Items**.

### What you see

| On the screen | What it is |
|---|---|
| The map | Your floor plan seen from above. The kitchen, register and restroom are green; tables and decorations are blue. Each table set is one table on the map. |
| A **dot** | A waiter. The dot marks where that waiter stands when there is nothing to do. |
| The blue **triangle** | The spot inside the entrance where arriving guests wait to be seated. |
| An **R** on a table | The table is reserved (see Reserve below). |
| **Type:** and **Item:** | What you last clicked. |
| **Waiter:** list | Who looks after what you clicked. "(No one assigned)" means nobody. |
| **Reserve** / **Unreserve** | Keeps the selected table empty for guests who booked it, or frees it again. Tables only. |

### Setting it up (do this before your first day)

1. **Click a table.** In the **Waiter** list, choose the waiter who serves it: he takes the orders there and serves
   the food. Do this for **every table**.
2. **Click the register** and choose a waiter for it: he takes the money.
3. **Click the blue triangle** and choose a waiter: he now also **seats arriving guests** when he is free (the
   *seating duty*). You may leave it at "(No one assigned)", but then you must seat every group yourself.
4. **Leave Reserve alone.** If a table shows **R**, click it and press **Unreserve**.
5. *(Optional)* **Drag each dot** to where that waiter should wait, for example next to his tables. Waiters always
   walk back to their spot, so a good spot saves time. Dots can only be moved while the restaurant is closed.
6. Press **OK**. If the game says "Every table and the register must have a waiter assigned.", some table or the
   register still shows "(No one assigned)": click it and choose a waiter.

With two or more waiters, share the tables between them and give the triangle to the one with the least to do.

- **Waiters only serve their own tables.** Unless you give them an order yourself, a waiter never serves another
  waiter's tables.
- **Seating is never fully automatic.** Even with the seating duty, the waiter only seats guests when he is free.
  When you see a group waiting at the door, click it, then click a free table.

The Floor Layout dialog's own hint sums it up:
"Decide where each waiter (dot) stands. If you have 2+ waiters, assign each one tables, the register and seating.
(Click on a triangle.)"

### Paths

Waiters walk around tables and decorations; they can't squeeze between them. When a waiter can't get somewhere,
the status line says so: "A waiter can't reach a guest's seat", "...the waiting area" (the triangle),
"...the restroom", "...the register", "...the kitchen". Open **General Settings > Place Items** and move tables or
decorations to open a path at least one square wide. While dragging an item, right-click to turn it.

### Reservations

See Reservations in chapter 7. In short: press **Reserve** only for a table that guests have booked, and press
**Unreserve** once the booking is over. **Reserved tables are never offered to walk-in guests**: if every table is
reserved, nobody comes in.

---

## 11. Cleaning

There are two kinds of cleaning: the **restaurant** and the **restroom**. Your staff only clean the restroom. The
restaurant itself must be cleaned by a **cleaning company**.

A clean restaurant leaves a good impression and affects your rating. Dirt hurts sales, and a dirty restaurant gets
visits from the health inspector (chapter 16). Cockroaches can appear too.

### Cleaning Status

The red bars show how dirty the restaurant (**Shop dirt**) and the restroom (**Restroom dirt**) are.

- **Restroom duty roster:** press **Add Cleaner**, choose a waiter in the list and press **Add**. **Remove Cleaner**
  takes someone off the roster. In the **Roster**, an x marks who does the next cleaning.
- **Every h:mm:** how often the restroom is cleaned. **Next cleaning** shows when. Set it by how fast the restroom
  gets dirty: this depends mostly on the restroom's grade and the number of guests.
- **Clean Restroom:** clean it now.

### Cleaning Company

A cleaning company cleans the whole restaurant. **On the day of the cleaning you cannot open**: the restaurant
takes a day off. If you have a day off set, the cleaning is done on that day.

There are two courses, the **Light Course** and the **Heavy Course**. The Light Course is cheaper; the Heavy Course
cleans more thoroughly. Tick **Book Tomorrow** to book a cleaning for tomorrow. **Last cleaned** shows how many days
ago the last cleaning was.

---

## 12. Settings, equipment and renovation

**Settings > General Settings** opens the same pages as when you opened the restaurant (chapter 5): General
Settings, Change Exterior, Change Interior, Place Items and Equipment, plus **Loan** and **Renovation**. Some
settings can only be changed while closed.

### Renovation

The **kitchen**, **register**, **restroom** and **air conditioning** get old. That affects how well they work and
how they look, so renovate them regularly. Each has a **Cost** and a **Renovate** button; you pay when you renovate.

When one of them gets too old, the status line warns you ("The kitchen is too old to use. Replace or renovate
it."). If you don't act, a final warning follows: "...so we cannot open from tomorrow." Replace or renovate it in
time.

---

## 13. Money: rent, upkeep, loans and the Monthly Report

Your **Funds** are shown in the info window. All money is in Taiwan dollars (NT$). Money comes in from **sales**
(and some bonuses). It goes out on:

- **Food:** the ingredients bought each morning;
- **Payroll:** the staff's hourly wages;
- **Rent:** paid at each month end;
- **Upkeep** of the exterior, interior, fixed items, decorations and equipment, paid at each month end;
- **Power**, **Supplies**, **Claims** and other costs;
- **interest** and repayments on loans.

If you run out of money the game says "Not enough funds. Consider a loan or relocating."

### Loan

**Settings > General Settings > Loan.** You can borrow from **NT$1,000,000 to NT$10,000,000**, up to your **Credit
limit**. The amount is entered in units of NT$10,000 ("x NT$10k"). Loans run **3 years at 5% a year**. Choose the
amount and press **Show Schedule** to see the monthly repayments and the monthly rate for each year, then press
**Borrow**. Repayments are taken at each month end. Asking for more than your limit is refused ("The requested
amount exceeds your credit limit. Loan denied.").

Only borrow if you really must. A loan has to be paid back, and the game doesn't let you repay early.

---

## 14. Magazines, ratings and stars

At the end of every month, three kinds of magazine rate restaurants. Their ratings make your restaurant known and
popular.

- **The gourmet magazine** is the most respected. It gives your restaurant its **star level** (0 to 5 stars). The
  star level decides what you can buy, which dishes you can serve and which locations you can move to.
- **The city magazine**, *Formosa Foodtime*, ranks restaurants all over Taiwan (**City Magazine Ranking**).
- **The local magazine** of each location ranks the restaurants there (**Local Magazine Ranking**). Each location
  has its own: *Night Market Scoop*, *Keelung Eats*, *Ximending WOW!* and so on (Appendix A).

Each ranking dialog shows the top restaurants, your place ("This month: #11", "Not ranked.") and **Your Results**: a
small number for each category (sales and profit per month, guests, ratings, cooking, waiter speed). These are not
money amounts.

### Gaining stars

To gain a star, your restaurant must meet **every** requirement of the next level. These are the game's own values
*(game data)*. The **Gourmet Magazine Rating** dialog shows the same items ("Needs Improvement" marks what is
missing).

| Requirement | 1 star | 2 stars | 3 stars | 4 stars | 5 stars |
|---|---|---|---|---|---|
| Sales/mo | NT$45,000 | NT$80,000 | NT$160,000 | NT$400,000 | NT$600,000 |
| Profit/mo | NT$0 | NT$50,000 | NT$100,000 | NT$150,000 | NT$200,000 |
| Guests/mo | 200 | 400 | 800 | 1,000 | 1,500 |
| Guests (total) | 300 | 700 | 2,000 | 5,000 | 10,000 |
| Local rating | 0 | 50 | 80 | 90 | 120 |
| Visitor rating | 0 | 50 | 80 | 90 | 120 |
| Cooking (cooks' average skill) | - | - | 40 | 40 | 65 |
| Waiter speed (average) | - | - | 50 | 70 | 65 |
| Staff morale (average) | - | - | 30 | 40 | 50 |
| Reputation (from magazine and TV features) | - | - | 5 | 10 | 15 |
| Best city rank | - | - | top 20 | top 10 | No.1 |
| Best local rank | - | top 20 | top 10 | No.1 | No.1 |
| Sales (total), 1 star only | NT$45,000 | - | - | - | - |

As the star level rises, new **items**, **staff**, **locations**, **interior and exterior styles** and **dishes**
become available, and sometimes something unexpected appears! There are bonuses too. The game announces them with
these messages:

| Bonus | Message |
|---|---|
| Reaching 1 star | "We ranked up! Bonus: NT$400,000." |
| Reaching 2 stars | "We ranked up! Bonus: NT$450,000." |
| Reaching 3 stars | "We ranked up! Bonus: NT$500,000." |
| Reaching 4 stars | "We ranked up! Bonus: NT$550,000." |
| Reaching 5 stars | "We ranked up! Bonus: NT$1 million." |
| First time in the local magazine ranking | "You made the local mag rankings! First-time bonus: NT$200,000." |
| First time No.1 in the local magazine | "Congrats! Local mag No.1 at last! First-time bonus: NT$1 million." |
| First time in the city magazine ranking | "Ranked in the City mag at last! NT$500,000!" |
| First time No.1 in the city magazine | "Wow! First City mag No.1! NT$1 million!" |
| In the local ranking / at local No.1 | "Local mag ranking! Bonus: NT$50,000." / "Yay! Local mag No.1! Bonus: NT$200,000." |
| In the city ranking / at city No.1 | "City mag ranking! Bonus: NT$100,000." / "City mag No.1! Bonus: NT$500,000." |

### The Greatest Restaurant of the Year

At the end of the year the awards ceremony takes place ("This year's awards ceremony begins!"). The very best
restaurant is nominated, and if it wins, you see the ending movie and receive the recipe for a **Dream Dish**
("Your award and the Dream Dish recipe!!"). You can keep playing afterwards.

---

## 15. Moving to a new location

**Settings > Relocate** opens the Location map. As your star level rises, more locations become available (chapter
5). **When you move, your deposit is refunded in full, but everything you bought for the old shop (kitchen, tables
and so on) is left behind** ("If you relocate, your deposit is refunded in full, but you can no longer use your
items. Continue?"). You then build and furnish the new shop.

**Tip:** if a big restaurant keeps doing badly, consider moving back to a smaller shop.

---

## 16. Events

### Messages

During the game, messages appear in dialogs to show what is happening. Some give advice about running the
restaurant, so read them. The status line also shows short messages:

| Message | What to do |
|---|---|
| Is it too cold / hot in here? | Change the air conditioning |
| The restroom looks too dirty. | Clean the restroom more often |
| The kitchen is swamped. | Hire another cook, take dishes off the menu or shorten cook times |
| ... seems overwhelmed. | That person has too much work: share it out |
| ...'s satisfaction seems low. | Check the wage and the workload |
| The restaurant is getting dirty... | Book a cleaning company |
| ...is too old to use. | Renovate or replace it |
| A waiter can't reach... | Rearrange the tables (chapter 10) |

### Events

As the game goes on, events happen: magazines come to interview you, TV crews film you, fires break out, robbers
strike. Disasters can be prevented, or their losses reduced to a minimum.

**Example: fire.** Without precautions, a kitchen fire costs you NT$200,000 and you must close the next day. With
**Fire Safety** equipment you only lose NT$1,000.

The game's events, with what their messages say:

| Event | Effect |
|---|---|
| Cockroach Sighting | A cockroach puts the guests off their food |
| Kitchen Fire | With Fire Safety: NT$1,000. Without: NT$200,000 in damage and closed the next day |
| Gas Leak | Repairs cost NT$500, and the guests lose their appetite |
| A/C Breakdown | The air conditioning stops until it is repaired |
| Typhoon | Fewer guests that day |
| Health Inspection | Clean: passed. A bit dirty: NT$1,000 fine. Filthy: NT$10,000 fine |
| Dine and Dash | A group leaves without paying |
| Register Robbery | All the money in the register is stolen; with Cameras the police catch the robber and it comes back |
| Armed Robbery | NT$100,000 plus the day's sales are taken; Cameras and Guard Service get it all back |
| Night Burglary | Yesterday's takings are stolen; an Infrared Alarm gets them back |
| Rival Opens | A new (or big) restaurant opens nearby and some guests go there |
| New Attraction Opens | A restaurant row forms nearby: more passers-by |
| Food Prices Soar / Drop | Ingredient costs change |
| Celebrity Visit | A celebrity eats at your restaurant |
| TV Coverage | A TV crew films you: a big boost to your reputation |
| Magazine Interview | A magazine interviews you: a boost to your reputation |
| Rent Increase | Rent goes up by 20% |
| Menu Trend | Hamburg Steaks, Omelettes or Noodles become fashionable |
| Waiter Quits | A waiter quits for personal reasons |

---

## 17. Strategy

### The first step

At the start you can only open in one place, **Zhongli Night Market**. Its guests don't spend much, but everything
starts small. Don't be in a hurry to move: reach the next star level first, then move to a location that suits you.

The layout inside the shop matters a lot. If the layout is too winding, the waiters walk too far and it hurts your
sales. With two or more waiters, each one has an area to look after. Waiters follow fixed patterns: when they are
free, they return to their standby point. Making the waiters walk as little as possible while getting the most done
is the owner's job.

### Know your customers

Outside the restaurant, crowds come and go: these are the people of your location. Depending on the time, there are
more or fewer of them. Guest numbers and data (**Restaurant Data**) help a lot when you set dish prices and order
ingredients. Each location's description (Appendix A) tells you who comes and what they care about: a hot-spring
resort full of holiday visitors needs a different restaurant from a street of cram schools.

### Shop equipment

Different locations' guests expect different levels of trend and luxury. Besides tables, a kitchen and a restroom,
consider security: theft and fire. If you have the money, buy the **Infrared Alarm** and the **Fire Safety**
equipment. Fires are rare, but if one happens you lose a lot. With fire equipment the damage is small and you can
keep going.

### Keep it clean

Cleaning has two parts, the dining room and the restroom; your staff only clean the restroom, so for the dining room
you must book a cleaning company. The restaurant can't open on cleaning day, so if you have a day off set, schedule
the cleaning for it. A restaurant doesn't stay clean just because you clean it once in a while: be prepared to clean
again and again. Don't wait until it's filthy: poor hygiene brings the health inspector.

### The menu

There are few limits on the menu, but specials draw in guests, even when the economy is bad. Mix the Western-style
classics with Taiwanese favourites to suit your location, and keep plenty of drinks. There is also a legendary
"Dream Dish".

### Weather

Rain lowers guest numbers a little. A typhoon brings fewer guests for the day.

### Wages, prices and other tricks

The Bistro's printed manual lists tricks that exploit the game. Challenge Taiwan runs on the same engine, but they
have not been tested in this edition, and some may break your save. Use at your own risk:
- Hire staff, then set a very low wage in the **Waiter** or **Cook** tab and raise it again later: they are
  delighted with the raise.
- Typing a negative wage for a waiter makes him earn you money every hour.
- At the start of a day, check **Today's Data** for reservations. If there are none, set every price very high (not
  so high that your total goes over 2 billion, or it turns negative). Then watch the street: now and then a
  passer-by walks four or five times faster than the others. Drag that person to your door with the left button
  held down: if he comes in, he spends a fortune. (It may take a few tries.)
- **Overlapping tables:** put a table in storage, buy a table set of the same size in another style and place it on
  the old table's spot, then take the old one out of storage onto the same spot. The game does not complain about
  the overlap, and you seat more guests.
- **Herd effect:** set the seating (triangle) duty to "(No one assigned)" and seat guests yourself. Always keep one
  4- or 6-seat table free so that a queue forms at the door; when a group leaves, fill the table. A queue of one or
  two groups attracts passers-by.

---

## 18. Differences from The Bistro

If you have played The Bistro - English Edition, this is what changes:

- **Places:** 14 Taiwanese locations instead of 16 Tokyo districts. You start at Zhongli Night Market.
- **Money:** Taiwan dollars. Starting funds, prices, wages, bonuses and the star requirements are all set in NT$
  (chapter 14).
- **Guests:** two new types, soldiers and tourists.
- **Staff:** 26 cooks and 41 waiters and waitresses with new names, faces, wages and introductions (most reuse a
  Bistro 1 employee's stats).
- **Menu:** the Pasta and Omelettes categories are replaced by Noodles and Hot Pots (the omelette dishes are now
  Rice Dishes), with many Taiwanese dishes and drinks. The prize dish is the Dream Dish.
- **Options and Help menus:** **Music** turns the background music on or off; **Ting Hsiao-chin Video...** plays the
  music video.
- **Versions:** the official update 1.05 fixes several bugs (chapter 2).

---

## 19. Troubleshooting

### The game closes during the opening movie

Opening **Help > Ting Hsiao-chin Video...** while the opening movie plays closes the game (a bug of the original
game). Wait for the title screen. If the game closes at any other time, please report it under Issues on the project
page, saying what you were doing.

### Nobody comes in

- **Are your tables reserved?** This is the most common cause. Reserved tables are never offered to walk-ins. Open
  **Settings > Floor Layout**, click each table marked **R** and press **Unreserve**.
- **Are you open?** Check the business hours and the day off (**General Settings**). Is today a cleaning-company
  day?
- **Is there a free table big enough?** A group only comes in if a free table fits them all. Add some 4- and 6-seat
  tables if groups pass by.
- **Is the queue full?** Seat the waiting groups.
- **Does your restaurant suit the location?** Compare your exterior, interior and uniforms with what the location's
  guests expect (Appendix A), and your prices with their spending.
- **Is it night?** Check the street traffic: some locations are empty at certain hours.

### Guests leave angry

- **Waiting at the door** (a number over their heads, "group(s) waiting for a table" in the status line): nobody
  seated them. **Click the group, then click a free table.** Waiters only seat guests when they are free and have
  the seating duty (the triangle in Floor Layout).
- **Waiting to order or pay:** you have too few waiters, or their areas are badly shared. Click the bubble, then a
  free waiter.
- **Waiting for food:** "The kitchen is swamped." Hire another cook, share the dishes between cooks (**Cooked by**),
  shorten cook times or take slow dishes off the menu.
- **Out of stock:** raise the **Order qty** of popular dishes and keep drinks on the menu.
- **Discomfort:** a dirty restroom or restaurant, the wrong room temperature, uncomfortable tables.

### "A waiter can't reach the ..."

Tables or decorations block the way. Open **Settings > General Settings > Place Items** and leave a path at least
one square wide from every waiter's dot (Floor Layout) to the kitchen's serving side, the register, the restroom,
the entrance triangle and one side of every table. It is usually easiest to move tables and decorations. Check
that the kitchen, register and restroom face open floor: **right-click while dragging an item to turn it**.

### Floor Layout won't close

"Every table and the register must have a waiter assigned." Click each table and the register in turn; wherever the
**Waiter** list shows "(No one assigned)", choose a waiter. See chapter 10.

### Staff quit

Watch the faces in the Staff List. Raise wages, give more leave, or hire more staff so that nobody is overworked.

### "Not enough funds"

Take a loan (**General Settings > Loan**) or move to a cheaper location. Cut upkeep: expensive decorations and
security equipment cost money every month.

### "...cannot open from tomorrow"

The kitchen, register or restroom is too old. Renovate it (**General Settings > Renovation**) or replace it.

### A saved game won't load

Games saved with version 1.0 and version 1.05 are not compatible (chapter 2). Load them in the version that saved
them.

### "Please set the last order time to 23:50 or earlier."

Version 1.05 does not allow a later last order. Set it to 23:50 or earlier in **General Settings**.

## 20. Appendices: game data tables

These tables list the names exactly as the English edition shows them.

### Appendix A: Locations

The locations in the game's order, with each one's local magazine and the description the Location map shows. You
start at Zhongli Night Market; the others open as your restaurant gains stars. The city magazine for all of Taiwan
is *Formosa Foodtime*.

| No. | Location | Local magazine |
|---|---|---|
| 1 | Zhongli Night Market | Night Market Scoop |
| 2 | Hsinchu City God Temple | Taiwan Snacks |
| 3 | Keelung Miaokou | Keelung Eats |
| 4 | Taipei Nanyang Street | Eat All Taipei |
| 5 | Yilan Jiaoxi | Lanyang Report |
| 6 | Taichung Zhonghua Road | Eat Drink Man Woman |
| 7 | Taipei Ximending | Ximending WOW! |
| 8 | Tainan | Tainan Up |
| 9 | Taipei Beitou | City Life |
| 10 | Hualien Taroko | Gourmet Style |
| 11 | Kaohsiung Xinjuejiang | Gourmetism |
| 12 | Hengchun Kenting | South Taiwan Club |
| 13 | Taipei Dinghao | Good Eaters |
| 14 | Taipei Tianmu | Go Go |

- **Zhongli Night Market:** A mix of homes and shops. Busy on holidays and after dark, but most customers don't spend much.
- **Hsinchu City God Temple:** Big crowds gather around the City God Temple, mostly older folks and families. They don't ask for much luxury or trendiness.
- **Keelung Miaokou:** Near Keelung Harbor, but not in the busy city center. Plenty of visitors spend money here, and the crowds only grow at night.
- **Taipei Nanyang Street:** Cram schools everywhere. Busy foot traffic means strong demand for restaurants. Customers range from students to office workers. No need to be very upscale here.
- **Yilan Jiaoxi:** A famous natural hot spring resort. Mostly holiday visitors, who spend a bit more than most.
- **Taichung Zhonghua Road:** Taichung is the transport hub between north and south, drawing all kinds of customers. Big crowds that spend well, but keep the shop clean and trendy.
- **Taipei Ximending:** Greater Taipei's top hangout for young people. They demand trendiness and some luxury too. An even wider crowd on holidays.
- **Tainan:** A thriving business area with easy transport that draws big crowds, mostly office workers. They care about luxury and cleanliness.
- **Taipei Beitou:** The Beitou hot springs have always been popular. A mixed crowd, mostly tourists, busy on weekdays and holidays alike. They spend well, but expect more luxury.
- **Hualien Taroko:** An upscale restaurant in the national park. A shop that gets noticed. Mostly tourists from home and abroad. Pricey, but worth it. Customers expect ever more luxury.
- **Kaohsiung Xinjuejiang:** Department store towers and upscale shops all around. An ideal shopfront. A colorful mix of customers, busy on weekdays and holidays alike.
- **Hengchun Kenting:** A famous resort in southern Taiwan. A very wide range of customers, with huge crowds on holidays. Luxury matters here.
- **Taipei Dinghao:** A typical office district, packed with famous brand stores. Very busy on weekdays and holidays, even late at night. Customers expect top trendiness and luxury.
- **Taipei Tianmu:** Taipei's most exclusive area. Customers are very trend-conscious and expect plenty of luxury, but don't mind the prices.

### Appendix B: Dishes

**Cost** is the standard ingredient cost of one portion; you set the price yourself. **Time** is the standard
cooking time in game minutes. **Popularity** is how classic and popular the dish is (0-100). **Goes with** is the
drink that suits it: if it isn't on the menu, the guests are disappointed. Where two drinks are listed, the
game's data names both; it is untested whether one is enough, so keep both on the menu to be safe. Dishes marked 4 stars and above appear
late; the Dream Dishes are the prizes of The Greatest Restaurant of the Year. A few dishes keep the English names Wayi
gave them (for example PA PA LA and BE YOUR FRIEND).

\* *not set:* the game's data names no drink for this dish.

**Alcohol**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Lager Beer | 0 | NT$10 | 5 min | 90 | - |
| Red Wine | 0 | NT$20 | 5 min | 80 | - |
| White Wine | 0 | NT$20 | 5 min | 80 | - |
| Taiwan Draft Beer | 1 | NT$20 | 5 min | 80 | - |
| Taiwan Dark Beer | 1 | NT$20 | 5 min | 80 | - |
| Blue Hawaii | 2 | NT$22 | 5 min | 80 | - |
| Tim + Martini | 2 | NT$25 | 5 min | 80 | - |
| Wu Chia Pi Liquor | 3 | NT$23 | 5 min | 80 | - |
| Aged Shaoxing Wine | 3 | NT$28 | 5 min | 80 | - |
| Deer Antler Wine | 3 | NT$30 | 5 min | 80 | - |

**Soft Drinks**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Hot Coffee | 0 | NT$20 | 5 min | 80 | - |
| Orange Juice | 0 | NT$20 | 5 min | 80 | - |
| Black Tea | 0 | NT$15 | 5 min | 80 | - |
| Wild Grape Juice | 1 | NT$20 | 5 min | 80 | - |
| Iced Coffee | 1 | NT$20 | 5 min | 80 | - |
| Long Island Iced Tea | 2 | NT$25 | 5 min | 100 | - |
| Papaya Milk | 2 | NT$25 | 5 min | 100 | - |
| Bubble Milk Tea | 2 | NT$25 | 5 min | 100 | - |
| Mixed Juice | 3 | NT$30 | 5 min | 100 | - |

**Hamburg Steaks**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Classic Hamburg Steak | 0 | NT$25 | 25 min | 90 | Beer |
| Cheese Hamburg Steak | 1 | NT$33 | 30 min | 34 | Red wine |
| German Hamburg Steak | 1 | NT$35 | 27 min | 40 | Red wine |
| Daikon Hamburg Steak | 2 | NT$38 | 25 min | 50 | Red wine |
| Pumpkin Hamburg Steak | 2 | NT$40 | 32 min | 34 | Beer |
| Tomato Hamburg Steak | 3 | NT$43 | 30 min | 40 | Red wine |
| Mushroom Hamburg Steak | 3 | NT$42 | 32 min | 60 | Red wine |
| Hamburg and Fried Shrimp | 3 | NT$42 | 30 min | 80 | Red wine |

**Meat Dishes**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Sirloin Steak | 0 | NT$30 | 30 min | 45 | Red wine |
| Sliced Goose | 0 | NT$25 | 25 min | 35 | Beer |
| Roast Beef | 1 | NT$34 | 25 min | 40 | Red wine |
| Ginger Pork | 1 | NT$33 | 22 min | 75 | Beer |
| Herbal Pork Ribs | 1 | NT$34 | 35 min | 35 | Beer |
| Stir-Fried Beef | 2 | NT$41 | 25 min | 35 | Beer |
| Hakka Stir-Fry | 2 | NT$39 | 30 min | 35 | Beer or Red wine |
| Be Nice to Me | 2 | NT$38 | 28 min | 35 | Beer or Red wine |
| Sesame Oil Chicken | 2 | NT$40 | 29 min | 35 | Red wine or Beer |
| Herb Roast Chicken | 3 | NT$43 | 35 min | 15 | White wine |
| Short Ribs in Red Wine | 3 | NT$41 | 35 min | 45 | Red wine |
| Chicken Saute | 3 | NT$40 | 30 min | 28 | White wine |
| Oven-Roasted Lamb | 3 | NT$48 | 35 min | 35 | Red wine |
| PA PA LA | 3 | NT$40 | 32 min | 35 | White wine |
| WALKING 2000 | 3 | NT$46 | 26 min | 35 | White wine |
| Softshell Turtle King | 3 | NT$48 | 27 min | 35 | White wine |
| Line Busy | 4 | NT$50 | 40 min | 35 | Beer or White wine |
| Let's Go | 4 | NT$51 | 38 min | 35 | Beer or Red wine |

**Noodles**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Spaghetti Meat Sauce | 0 | NT$25 | 25 min | 85 | White wine |
| Eight-Treasure Noodles | 0 | NT$21 | 20 min | 45 | Beer |
| Napolitan Spaghetti | 1 | NT$35 | 26 min | 70 | White wine |
| Salmon Lasagna | 1 | NT$29 | 25 min | 50 | White wine |
| Danzai Noodles | 1 | NT$33 | 21 min | 45 | Beer or Red wine |
| Angelica Duck Vermicelli | 1 | NT$35 | 24 min | 45 | Beer |
| Intestine Vermicelli | 2 | NT$31 | 23 min | 45 | Beer or White wine |
| Trout Noodles | 2 | NT$36 | 25 min | 45 | Beer or White wine |
| Lamb Fried Noodles | 2 | NT$37 | 25 min | 45 | Beer or Red wine |
| Tainan Eel Noodles | 2 | NT$37 | 22 min | 45 | Beer |
| Sausage Spinach Pasta | 3 | NT$45 | 23 min | 48 | Beer |
| Linguine Vongole | 3 | NT$46 | 26 min | 38 | White wine |
| Tomato Spaghettini | 3 | NT$35 | 24 min | 70 | Red wine |
| Squid Ink Spaghetti | 3 | NT$41 | 30 min | 9 | White wine |
| Spinach Cheese Pasta | 3 | NT$38 | 29 min | 50 | White wine |
| Fresh Tomato Fettuccine | 3 | NT$38 | 29 min | 53 | White wine |
| Japanese-Style Pasta | 3 | NT$38 | 29 min | 43 | White wine |
| Spicy Seafood Pasta | 3 | NT$39 | 25 min | 58 | White wine |
| Natto Spaghetti | 3 | NT$40 | 25 min | 15 | Beer |
| Pasta Primavera | 3 | NT$41 | 26 min | 45 | Beer |
| Fengding Fish Noodles | 3 | NT$39 | 20 min | 45 | Beer or White wine |
| Beef Noodle Soup | 3 | NT$37 | 25 min | 45 | Beer or Red wine |

**Fried Foods**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Beef Croquettes | 0 | NT$26 | 25 min | 68 | Beer |
| Stinky Tofu | 0 | NT$23 | 24 min | 85 | Beer |
| Fried Cod | 1 | NT$35 | 25 min | 60 | Beer |
| Fried Wontons | 1 | NT$25 | 27 min | 85 | Beer or White wine |
| Fried Spring Rolls | 1 | NT$33 | 24 min | 85 | Beer or White wine |
| Fried Shrimp | 2 | NT$44 | 30 min | 90 | White wine |
| Pork Loin Cutlet | 2 | NT$32 | 31 min | 87 | Beer |
| Tempura | 2 | NT$30 | 20 min | 85 | Beer |
| Crab Cream Croquettes | 3 | NT$42 | 30 min | 75 | White wine |
| Minced Meat Cutlet | 3 | NT$38 | 28 min | 85 | Beer |
| Fried Oysters | 3 | NT$39 | 28 min | 75 | Beer |
| Fried Pork Ribs | 3 | NT$39 | 30 min | 73 | Beer |
| Fried Crab and Shrimp | 3 | NT$39 | 30 min | 65 | Beer |
| Seafood Fry Trio | 3 | NT$45 | 33 min | 75 | Beer |
| Pork Fillet Cutlet | 3 | NT$35 | 33 min | 85 | Beer |
| It's You | 4 | NT$50 | 25 min | 85 | Beer or White wine |

**Gratin/Doria**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Macaroni Gratin | 0 | NT$23 | 36 min | 68 | White wine |
| Meat Doria | 1 | NT$28 | 35 min | 52 | Red wine |
| Vegetable Gratin | 2 | NT$34 | 30 min | 30 | Beer |
| Chicken Doria | 3 | NT$39 | 35 min | 45 | White wine |
| Shrimp Gratin | 3 | NT$40 | 36 min | 65 | White wine |
| Shrimp Doria | 3 | NT$42 | 36 min | 65 | White wine |
| Seafood Doria | 3 | NT$44 | 36 min | 50 | White wine |
| Dragon King Gratin | 3 | NT$39 | 36 min | 50 | White wine |

**Rice Dishes**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Omelettes | 0 | NT$20 | 20 min | 89 | White wine |
| Pork Curry | 0 | NT$25 | 16 min | 90 | Beer |
| Hayashi Rice | 1 | NT$29 | 20 min | 88 | Red wine |
| Chicken Rice | 1 | NT$30 | 16 min | 50 | Beer |
| Hayashi Omelette Rice | 2 | NT$38 | 22 min | 32 | White wine |
| Beef Curry | 2 | NT$31 | 19 min | 80 | Red wine |
| Cheese Omelette Rice | 3 | NT$40 | 20 min | 40 | White wine |
| Mixed Gravy Rice | 3 | NT$43 | 16 min | 63 | Beer |
| Shrimp Gravy Rice | 3 | NT$45 | 16 min | 69 | Beer |
| Pork Cutlet Curry | 3 | NT$40 | 30 min | 75 | Beer |
| Vegetable Curry | 3 | NT$35 | 18 min | 50 | Beer |
| Curry Omelette Rice | 3 | NT$30 | 22 min | 32 | Beer |

**Hot Pots**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Korean Hot Pot | 1 | NT$35 | 20 min | 80 | Red wine or Beer |
| Clay Pot Fish Head | 2 | NT$37 | 25 min | 80 | White wine or Beer |
| Tom Yum Seafood Hot Pot | 3 | NT$45 | 25 min | 80 | White wine or Beer |
| Seafood Hot Pot | 3 | NT$45 | 21 min | 80 | Beer or White wine |
| Shanghai Spicy Hot Pot | 3 | NT$44 | 20 min | 80 | Beer or White wine |
| BE YOUR FRIEND | 4 | NT$58 | 23 min | 80 | Red wine |

**Dream Dishes**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Game | award | NT$200 | 5 min | 100 | Red wine |
| Oh Yeah | award | NT$200 | 5 min | 100 | Red wine |

**Specials**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Chef's Special Meat | 3 | NT$100 | 10 min | 100 | Beer |
| Mystery Dish | 3 | NT$50 | 15 min | 80 | Red wine |
| Chef's Special Fry | 4 | NT$50 | 10 min | 100 | Beer |
| Chef's Special Pilaf | 4 | NT$100 | 10 min | 100 | Beer |
| Chef's Seafood Doria | 4 | NT$100 | 10 min | 100 | Beer |
| Chef's Potage | 4 | NT$100 | 10 min | 100 | Beer |
| Legendary Dish | 4 | NT$50 | 15 min | 85 | White wine |

**Others**

| Dish | Stars | Cost | Time | Popularity | Goes with |
|---|---|---|---|---|---|
| Sandwich | 0 | NT$22 | 15 min | 60 | Beer |
| Rice Noodle Soup | 0 | NT$20 | 15 min | 60 | Beer |
| Beef Stew | 1 | NT$33 | 29 min | 81 | Red wine |
| Ba-wan | 1 | NT$30 | 18 min | 85 | White wine |
| Bean Noodle Thick Soup | 1 | NT$30 | 15 min | 85 | White wine |
| Shrimp Thick Soup | 2 | NT$35 | 25 min | 85 | not set* |
| Stir-Fried Squid | 2 | NT$35 | 15 min | 85 | White wine |
| Mushroom Pork Thick Soup | 2 | NT$35 | 18 min | 85 | White wine |
| Braised Eel Thick Soup | 2 | NT$35 | 29 min | 80 | Red wine |
| Cabbage Rolls | 3 | NT$37 | 29 min | 80 | Red wine |
| Strawberries and Cream | 3 | NT$40 | 25 min | 49 | White wine |
| Seafood Pizza | 3 | NT$45 | 25 min | 60 | Beer |
| Combination Pizza | 3 | NT$42 | 25 min | 65 | Beer |
| Pork Rib Soup | 3 | NT$40 | 25 min | 85 | not set* |
| Seafood Congee | 3 | NT$40 | 25 min | 85 | not set* |
| Singapore Bak Kut Teh | 3 | NT$38 | 24 min | 85 | not set* |

### Appendix C: Staff

**Asking/hr** is the hourly wage they ask for. **Exp.** is years of experience. Stats run from 0 to 100 (chapter 8 explains them). **Good at** and **Weak at** are dish categories.

**Cooks**

| Cook | Age | Exp. | Asking/hr | Good at | Weak at | Speed | Skill | Talent | Learning | Patience | Love |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chen Pien-pien | 42 | 0 | NT$240 | Meat Dishes | Noodles | 60 | 70 | 90 | 50 | 55 | 45 |
| Lee Ao | 39 | 0 | NT$220 | Fried Foods | Rice Dishes | 60 | 75 | 90 | 60 | 50 | 60 |
| Hsu Cheng-liang | 43 | 0 | NT$200 | Rice Dishes | Meat Dishes | 65 | 65 | 90 | 55 | 60 | 55 |
| Lien Chan | 40 | 0 | NT$210 | Gratin/Doria | Noodles | 70 | 70 | 95 | 50 | 55 | 50 |
| Sung Chu-yu | 47 | 0 | NT$240 | Noodles | Hamburg Steaks | 65 | 75 | 90 | 55 | 60 | 55 |
| Ting Hsiao-chin | 20 | 0 | NT$200 | Hamburg Steaks | Noodles | 60 | 60 | 80 | 65 | 55 | 65 |
| Kuo Fu-cheng | 29 | 3 | NT$140 | Fried Foods | Noodles | 25 | 44 | 52 | 1 | 8 | 25 |
| Tan Ko-hsin | 26 | 0 | NT$150 | Noodles | None | 56 | 30 | 80 | 79 | 20 | 95 |
| John Lawrence | 35 | 10 | NT$130 | Everything | Everything | 21 | 22 | 50 | 3 | 3 | 25 |
| Cheng Chao-kao | 25 | 2 | NT$170 | Rice Dishes | Fried Foods | 86 | 60 | 80 | 86 | 80 | 20 |
| Chang Chung-cheng | 31 | 6 | NT$180 | Hamburg Steaks | Fried Foods | 50 | 60 | 70 | 20 | 35 | 20 |
| Lee Li-jen | 27 | 3 | NT$160 | Meat Dishes | Noodles | 34 | 48 | 80 | 5 | 50 | 62 |
| Lu Ai-mei | 42 | 0 | NT$140 | Rice Dishes | Hamburg Steaks | 35 | 28 | 76 | 50 | 60 | 50 |
| Wu Ching-yi | 48 | 15 | NT$240 | Rice Dishes | Hamburg Steaks | 15 | 72 | 75 | 1 | 10 | 15 |
| Hsu Pai-wan | 35 | 8 | NT$200 | Rice Dishes | Meat Dishes | 60 | 44 | 90 | 50 | 50 | 50 |
| Chuang Niu-kou | 42 | 5 | NT$150 | Hot Pots | Rice Dishes | 20 | 40 | 98 | 10 | 65 | 60 |
| Wang Hsieh-pin | 46 | 0 | NT$200 | Fried Foods | Hamburg Steaks | 20 | 50 | 70 | 3 | 5 | 20 |
| Chen Wen-sheng | 51 | 0 | NT$140 | Gratin/Doria | Hamburg Steaks | 10 | 35 | 70 | 40 | 30 | 15 |
| Wu Wan-li | 26 | 0 | NT$180 | Rice Dishes | Hamburg Steaks | 80 | 44 | 95 | 60 | 50 | 15 |
| Chu Tou-wei | 27 | 0 | NT$230 | Noodles | Rice Dishes | 65 | 55 | 95 | 60 | 60 | 60 |
| Chang Wen-chih | 28 | 8 | NT$190 | Hamburg Steaks | Noodles | 35 | 40 | 55 | 45 | 60 | 80 |
| Weng Jen-fan | 17 | 0 | NT$150 | Noodles | Fried Foods | 76 | 33 | 75 | 91 | 50 | 38 |
| Lai Chia-mei | 30 | 5 | NT$180 | Gratin/Doria | Rice Dishes | 51 | 46 | 58 | 40 | 60 | 52 |
| Kung Li-li | 36 | 9 | NT$200 | Fried Foods | Hamburg Steaks | 32 | 75 | 80 | 5 | 45 | 76 |
| Kim Ka-hwan | 31 | 20 | NT$200 | Rice Dishes | Fried Foods | 53 | 73 | 75 | 5 | 50 | 15 |
| Chou Wen-sheng | 32 | 1 | NT$170 | Rice Dishes | None | 28 | 65 | 89 | 16 | 25 | 33 |

**Waiters and waitresses**

| Name | Age | Exp. | Asking/hr | Speed | Insight | Patience | Charm |
|---|---|---|---|---|---|---|---|
| Tseng Mei-tai | 26 | 2 | NT$60 | 25 | 30 | 30 | 75 |
| Ko Wen-yin | 24 | 3 | NT$65 | 72 | 15 | 50 | 33 |
| Chang Chia-hui | 29 | 5 | NT$70 | 91 | 25 | 32 | 13 |
| Tsao A-lan | 27 | 1 | NT$60 | 50 | 50 | 50 | 50 |
| Teng Kuang-ling | 38 | 5 | NT$70 | 45 | 2 | 2 | 26 |
| Kao Li-hung | 35 | 4 | NT$65 | 70 | 50 | 60 | 73 |
| Lee Chung-cheng | 29 | 0 | NT$60 | 15 | 50 | 35 | 15 |
| Huang Wei | 46 | 0 | NT$65 | 35 | 60 | 50 | 72 |
| Lee Li-hua | 31 | 5 | NT$65 | 69 | 57 | 20 | 28 |
| Lin Ching-ching | 18 | 0 | NT$65 | 32 | 50 | 70 | 69 |
| Liu Ying-mei | 27 | 0 | NT$60 | 29 | 75 | 70 | 89 |
| Chiang Hui-mei | 17 | 0 | NT$60 | 48 | 20 | 10 | 33 |
| Peng Hui-wen | 23 | 2 | NT$70 | 40 | 50 | 60 | 89 |
| Lin Che-ssu | 23 | 0 | NT$60 | 51 | 51 | 51 | 38 |
| Lee Tzu-shan | 27 | 2 | NT$60 | 40 | 40 | 40 | 60 |
| Lin Hsien-wei | 40 | 5 | NT$55 | 25 | 80 | 20 | 25 |
| Liu Ai-shan | 20 | 1 | NT$60 | 26 | 30 | 80 | 76 |
| Chen Yu-lien | 25 | 2 | NT$60 | 40 | 40 | 40 | 40 |
| Lan Hsiang-ju | 25 | 2 | NT$55 | 16 | 20 | 60 | 33 |
| Hu Miao-chih | 21 | 2 | NT$70 | 86 | 50 | 80 | 46 |
| Shangkuan Hui | 29 | 5 | NT$60 | 40 | 55 | 2 | 70 |
| Ho Shu-yuan | 24 | 0 | NT$65 | 89 | 10 | 2 | 15 |
| Huang Li-chi | 37 | 0 | NT$55 | 35 | 10 | 2 | 20 |
| Hsu Hsiao-yun | 35 | 0 | NT$65 | 65 | 10 | 2 | 80 |
| Niu Wen-wen | 25 | 0 | NT$50 | 35 | 10 | 2 | 18 |
| Chang Feng | 30 | 0 | NT$100 | 100 | 80 | 80 | 90 |
| Chi Hsiao-lan | 32 | 5 | NT$60 | 30 | 35 | 50 | 75 |
| Fang Wei | 24 | 1 | NT$60 | 35 | 40 | 30 | 65 |
| Fan Ya-hsuan | 29 | 1 | NT$60 | 50 | 2 | 12 | 46 |
| Hung Hsiu-fang | 24 | 1 | NT$60 | 35 | 60 | 12 | 75 |
| Chien Hsiang-ting | 27 | 1 | NT$60 | 50 | 35 | 35 | 60 |
| Tung Huai-min | 46 | 2 | NT$50 | 45 | 1 | 2 | 5 |
| Chiang Kuo-wei | 24 | 1 | NT$55 | 35 | 15 | 2 | 30 |
| Kuan Yung-yung | 40 | 1 | NT$60 | 40 | 50 | 2 | 76 |
| Lo Chi-chung | 29 | 0 | NT$65 | 60 | 35 | 2 | 45 |
| Ni Chia-wen | 24 | 0 | NT$65 | 56 | 60 | 2 | 50 |
| Yueh Yu-chun | 43 | 20 | NT$80 | 60 | 1 | 2 | 50 |
| Hu Hsueh-cheng | 41 | 0 | NT$70 | 25 | 40 | 2 | 70 |
| Tang Yu-ling | 27 | 0 | NT$60 | 30 | 15 | 2 | 90 |
| Tsai Yu-mei | 25 | 0 | NT$55 | 36 | 1 | 2 | 10 |
| Ting Hsiao-hsiao | 18 | 0 | NT$60 | 32 | 1 | 3 | 20 |

### Appendix D: Background music

The music you can choose in **General Settings**: Dream Bistro, Mellow 1, Mellow 2, Classical 1, Classical 2,
Tropical 1, Tropical 2, Pop, Mood Ballad, Rock 1, Rock 2 and Jazz.

### Appendix E: Guest types

The guest types in **Restaurant Data** (guests per hour by type, top guests): Senior, Middle-aged man, Middle-aged
woman, Middle-aged couple, Salaryman, Young salaryman, Office lady, Soldier, Young man, Young woman, Young couple,
High school boy, High school girl, Student couple, Schoolchild, Family and Tourist. **Soldier** and **Tourist** are
new in Challenge Taiwan.

### Appendix F: Items

**Size** is in floor squares (one square = one person's space). **Luxury**, **Trend** and **Comfort** add to the restaurant's atmosphere. For restrooms, **Cleanliness** is the restroom's grade (the printed manual calls it the cleanliness score): the higher it is, the more slowly the restroom gets dirty. Upkeep is paid every month end.

**Kitchens**

| Item | Stars | Size | Price | Upkeep/mo | Luxury |
|---|---|---|---|---|---|
| Standard S18 | 0 | 3x7 | NT$80,000 | NT$1,000 | 40 |
| Standard S2 | 0 | 3x7 | NT$82,000 | NT$1,000 | 15 |
| Standard 13 | 1 | 3x11 | NT$100,000 | NT$1,000 | 35 |
| Standard S99 | 1 | 3x7 | NT$160,000 | NT$1,000 | 50 |
| System Wood No.8 | 2 | 3x11 | NT$120,000 | NT$1,000 | 61 |
| Standard S2000 | 2 | 3x7 | NT$180,000 | NT$1,000 | 70 |
| Standard 5 | 3 | 3x11 | NT$140,000 | NT$1,000 | 50 |
| Standard 19 | 3 | 3x11 | NT$150,000 | NT$1,000 | 65 |
| Wide SS | 3 | 6x8 | NT$160,000 | NT$1,000 | 75 |
| Sky Z | 3 | 6x8 | NT$170,000 | NT$1,000 | 76 |
| System Brick No.1 | 3 | 3x11 | NT$180,000 | NT$1,000 | 67 |
| Wide JZ | 3 | 6x8 | NT$260,000 | NT$1,000 | 90 |
| Fire AA | 4 | 6x8 | NT$200,000 | NT$1,000 | 83 |
| Super Fire Z | 4 | 3x11 | NT$280,000 | NT$1,000 | 98 |
| Super Sky ZZ | 4 | 3x11 | NT$320,000 | NT$1,000 | 99 |

**Registers**

| Item | Stars | Size | Price | Upkeep/mo | Luxury |
|---|---|---|---|---|---|
| Register-Basic | 0 | 3x1 | NT$30,000 | NT$300 | 5 |
| Register-Standard | 0 | 3x1 | NT$40,000 | NT$300 | 3 |
| Register-Fresh 1 | 1 | 3x1 | NT$35,000 | NT$300 | 25 |
| Register-PSD01 | 1 | 3x1 | NT$68,000 | NT$300 | 50 |
| Register-Happy Maid | 2 | 3x1 | NT$40,000 | NT$300 | 45 |
| Register-Flat 1 | 3 | 3x1 | NT$52,000 | NT$300 | 34 |
| Register-Wayi 3 | 3 | 3x1 | NT$60,000 | NT$300 | 80 |
| Register-Lovely 77 | 3 | 3x1 | NT$72,000 | NT$300 | 40 |
| Register-009 | 3 | 3x1 | NT$105,000 | NT$300 | 95 |
| Register-Speed Z | 4 | 3x1 | NT$65,000 | NT$300 | 95 |

**Restrooms**

| Item | Stars | Size | Price | Upkeep/mo | Luxury | Cleanliness |
|---|---|---|---|---|---|---|
| Toilet-Brook No.1 | 0 | 2x3 | NT$35,000 | NT$300 | 5 | 18 |
| Toilet-Brook No.2 | 0 | 2x3 | NT$38,000 | NT$300 | 7 | 20 |
| Toilet-Forest39 | 1 | 2x3 | NT$68,000 | NT$300 | 42 | 30 |
| Toilet-Forest99 | 1 | 2x3 | NT$72,000 | NT$300 | 37 | 40 |
| Toilet-Seiryu Seven | 1 | 3x3 | NT$85,000 | NT$300 | 50 | 40 |
| Toilet-Lucky-W | 1 | 6x3 | NT$130,000 | NT$300 | 73 | 35 |
| Toilet-Wayi No.8 | 2 | 3x3 | NT$70,000 | NT$300 | 55 | 35 |
| Toilet-PSD No.5 | 3 | 3x3 | NT$65,000 | NT$300 | 33 | 38 |
| Toilet-Forest Scent No.9 | 3 | 3x3 | NT$100,000 | NT$300 | 55 | 85 |
| Toilet-Forest Scent No.5 | 3 | 3x3 | NT$140,000 | NT$300 | 70 | 55 |
| Toilet-'Hibiki' | 4 | 6x3 | NT$150,000 | NT$300 | 95 | 68 |
| Toilet-Clear Spring | 4 | 6x3 | NT$160,000 | NT$300 | 99 | 80 |
| Toilet-Clear Spring EX | 4 | 6x3 | NT$200,000 | NT$300 | 99 | 80 |
| Toilet-Fantasy | 4 | 6x3 | NT$230,000 | NT$300 | 99 | 90 |

**Table sets**

| Table set | Seats | Stars | Size | Price | Luxury | Trend | Comfort |
|---|---|---|---|---|---|---|---|
| Home No.1-1 | 1 | 0 | 1x2 | NT$1,000 | -10 | -5 | 0 |
| Home No.2-1 | 1 | 0 | 1x2 | NT$1,000 | -10 | -5 | 0 |
| Gray Pane No.1 | 1 | 0 | 1x2 | NT$1,100 | -5 | -5 | -2 |
| Standard Brown No.1 | 1 | 0 | 1x2 | NT$1,300 | -3 | -6 | -2 |
| Home No.1-2 | 2 | 0 | 1x4 | NT$1,400 | -10 | -5 | 0 |
| Home No.2-2 | 2 | 0 | 1x4 | NT$1,500 | -7 | -4 | 0 |
| Stripe No.2 | 2 | 0 | 1x4 | NT$2,200 | 0 | 3 | 3 |
| Plain White No.2 | 2 | 0 | 1x4 | NT$3,000 | 10 | -2 | 10 |
| Stripe No.4 | 4 | 0 | 2x4 | NT$3,000 | 0 | 3 | 3 |
| Home No.1-4 | 4 | 0 | 2x4 | NT$3,900 | 2 | 5 | 10 |
| Home No.2-4 | 4 | 0 | 2x4 | NT$3,900 | 3 | 6 | 8 |
| Plain White No.4 | 4 | 0 | 2x4 | NT$4,900 | 10 | -2 | 10 |
| Plain White No.6 | 6 | 0 | 3x4 | NT$6,000 | 10 | -2 | 10 |
| Home No.1-6 | 6 | 0 | 3x4 | NT$6,500 | 0 | 5 | 5 |
| Home No.2-6 | 6 | 0 | 3x4 | NT$6,500 | 0 | 5 | 4 |
| PSD No.8-2 | 2 | 1 | 1x4 | NT$1,000 | -20 | -20 | -15 |
| Wayi A-1 | 1 | 1 | 1x2 | NT$1,100 | -7 | -3 | 1 |
| Wayi A2-1 | 1 | 1 | 1x2 | NT$1,100 | -7 | -3 | 1 |
| PSD No.8-4 | 4 | 1 | 2x4 | NT$1,500 | -20 | -20 | -15 |
| Wayi A-2 | 2 | 1 | 1x4 | NT$1,600 | -6 | -3 | 2 |
| Wayi A2-2 | 2 | 1 | 1x4 | NT$1,700 | -6 | -2 | 3 |
| PSD No.8-6 | 6 | 1 | 3x4 | NT$2,200 | -20 | -20 | -15 |
| Wayi A-4 | 4 | 1 | 2x4 | NT$4,000 | 4 | 8 | 8 |
| Wayi A2-4 | 4 | 1 | 2x4 | NT$4,200 | 6 | 8 | 7 |
| Wayi A-6 | 6 | 1 | 3x4 | NT$6,500 | 1 | 7 | 5 |
| Wayi A2-6 | 6 | 1 | 3x4 | NT$6,700 | 2 | 7 | 5 |
| Wayi C-1 | 1 | 2 | 1x2 | NT$1,150 | -5 | -4 | 1 |
| SKY-1 | 1 | 2 | 1x2 | NT$1,250 | -6 | -2 | 1 |
| SKY EX-1 | 1 | 2 | 1x2 | NT$1,300 | -5 | 1 | 2 |
| Wayi C-2 | 2 | 2 | 1x4 | NT$1,800 | -2 | -4 | 3 |
| SKY-2 | 2 | 2 | 1x4 | NT$1,900 | -2 | 2 | 4 |
| SKY EX-2 | 2 | 2 | 1x4 | NT$1,950 | -3 | 6 | 4 |
| Wayi C-4 | 4 | 2 | 2x4 | NT$4,400 | 9 | 8 | 7 |
| SKY-4 | 4 | 2 | 2x4 | NT$4,700 | 6 | 10 | 8 |
| SKY EX-4 | 4 | 2 | 2x4 | NT$4,900 | 6 | 12 | 8 |
| Wayi C-6 | 6 | 2 | 3x4 | NT$6,800 | 5 | 3 | 6 |
| SKY-6 | 6 | 2 | 3x4 | NT$6,850 | 6 | 8 | 7 |
| SKY EX-6 | 6 | 2 | 3x4 | NT$6,900 | 6 | 10 | 7 |
| Oedo No.1 | 1 | 3 | 1x2 | NT$1,150 | -8 | -3 | 3 |
| Red Cloth-1 | 1 | 3 | 1x2 | NT$1,500 | 3 | -2 | 3 |
| Red Wall-1 | 1 | 3 | 1x2 | NT$1,500 | 8 | -5 | 3 |
| Edomaru No.2 | 2 | 3 | 1x4 | NT$1,500 | -5 | -5 | 0 |
| White Cloth-1 | 1 | 3 | 1x2 | NT$1,600 | 8 | 4 | 5 |
| Red Cloth-2 | 2 | 3 | 1x4 | NT$2,000 | 3 | 6 | 5 |
| Blue Blue | 1 | 3 | 1x2 | NT$2,100 | 0 | 7 | 0 |
| Italian Red | 1 | 3 | 1x2 | NT$2,100 | 3 | 3 | 1 |
| Plane No.1 | 1 | 3 | 1x2 | NT$2,150 | 8 | -3 | 5 |
| Red Wall-2 | 2 | 3 | 1x4 | NT$2,200 | 9 | 2 | 5 |
| White Cloth-2 | 2 | 3 | 1x4 | NT$2,300 | 6 | 8 | 6 |
| Edomaru No.4 | 4 | 3 | 2x4 | NT$2,500 | -5 | -5 | 0 |
| Afternoon No.2 | 2 | 3 | 1x4 | NT$3,200 | 0 | 20 | 20 |
| French Red No.2 | 2 | 3 | 1x4 | NT$3,300 | 0 | 15 | 5 |
| True Blue No.2 | 2 | 3 | 1x4 | NT$3,300 | 0 | 15 | 5 |
| Edomaru No.6 | 6 | 3 | 3x4 | NT$3,300 | -5 | -5 | 0 |
| Fine Sky No.2 | 2 | 3 | 1x4 | NT$3,500 | 8 | 15 | 10 |
| Afternoon No.4 | 4 | 3 | 2x4 | NT$4,000 | 0 | 20 | 20 |
| French Red No.4 | 4 | 3 | 2x4 | NT$4,890 | 0 | 15 | 5 |
| True Blue No.4 | 4 | 3 | 2x4 | NT$4,890 | 0 | 15 | 5 |
| Fine Sky No.4 | 4 | 3 | 2x4 | NT$5,000 | 8 | 15 | 10 |
| Red Cloth-4 | 4 | 3 | 2x4 | NT$5,100 | 9 | 7 | 9 |
| Red Wall-4 | 4 | 3 | 2x4 | NT$5,400 | 10 | 8 | 9 |
| White Cloth-4 | 4 | 3 | 2x4 | NT$5,800 | 7 | 13 | 10 |
| Afternoon No.6 | 6 | 3 | 3x4 | NT$5,800 | 0 | 20 | 20 |
| French Red No.6 | 6 | 3 | 3x4 | NT$6,500 | 0 | 15 | 5 |
| True Blue No.6 | 6 | 3 | 3x4 | NT$6,500 | 0 | 15 | 5 |
| Red Cloth-6 | 6 | 3 | 3x4 | NT$7,000 | 8 | 10 | 9 |
| Fine Sky No.6 | 6 | 3 | 3x4 | NT$7,100 | 8 | 15 | 10 |
| Red Wall-6 | 6 | 3 | 3x4 | NT$7,100 | 7 | 12 | 9 |
| White Cloth-6 | 6 | 3 | 3x4 | NT$7,300 | 8 | 13 | 10 |
| High Life-1 | 1 | 4 | 1x2 | NT$1,800 | 10 | 5 | 7 |
| High Life-2 | 2 | 4 | 1x4 | NT$2,600 | 9 | 8 | 7 |
| High Life-4 | 4 | 4 | 2x4 | NT$6,500 | 12 | 13 | 10 |
| High Life-6 | 6 | 4 | 3x4 | NT$7,800 | 12 | 13 | 10 |

**Decorations**

| Item | Stars | Size | Price | Upkeep/mo | Luxury | Trend | Comfort |
|---|---|---|---|---|---|---|---|
| Tall Tree | 1 | 1x1 | NT$6,000 | NT$1,000 | 0 | 0 | 15 |
| Mini Palm | 1 | 1x1 | NT$7,000 | NT$1,000 | 0 | 11 | 2 |
| Benjamin | 1 | 1x1 | NT$10,000 | NT$1,000 | 2 | 13 | 3 |
| Coat Rack | 3 | 1x1 | NT$5,000 | NT$1,000 | 0 | 0 | 16 |
| Table Flower | 3 | 1x1 | NT$9,000 | NT$1,000 | 3 | 15 | 10 |
| Table Flower No.2 | 3 | 1x1 | NT$9,000 | NT$1,000 | -30 | 0 | 15 |
| Block Flower | 3 | 1x1 | NT$10,000 | NT$1,000 | 0 | 25 | 20 |
| Block Tree | 3 | 1x1 | NT$10,000 | NT$1,000 | 24 | 0 | 20 |
| Round Floor Lamp | 3 | 1x1 | NT$15,000 | NT$1,000 | 0 | 0 | 24 |
| Creator's Statue | 4 | 1x1 | NT$1,500,000 | NT$20,000 | 50 | -20 | 20 |
| Creator's Gold Statue | 4 | 1x1 | NT$2,000,000 | NT$20,000 | -30 | 30 | 20 |

**Exteriors**

| Style | Stars | Price | Upkeep/mo | Luxury | Trend |
|---|---|---|---|---|---|
| Green House | 0 | NT$40,000 | NT$300 | 15 | 42 |
| Champs Elysees | 0 | NT$48,000 | NT$300 | 15 | 40 |
| Finland | 1 | NT$65,000 | NT$300 | 20 | 45 |
| Bisector | 1 | NT$76,000 | NT$300 | 10 | 65 |
| City Gate | 1 | NT$78,000 | NT$300 | 12 | 65 |
| Brick Road | 1 | NT$79,000 | NT$300 | 9 | 5 |
| Red Pagoda | 1 | NT$80,000 | NT$300 | 18 | 35 |
| Provence | 2 | NT$75,000 | NT$300 | 40 | 40 |
| Glass Wood | 2 | NT$86,000 | NT$300 | 30 | 65 |
| Rocks | 2 | NT$90,000 | NT$300 | 1 | 53 |
| Castle | 2 | NT$96,800 | NT$300 | 21 | 56 |
| Brick Wall | 2 | NT$97,000 | NT$300 | 20 | 40 |
| Orange Cloth | 2 | NT$99,000 | NT$300 | 25 | 68 |
| Sun Shingle | 2 | NT$99,000 | NT$300 | 28 | 60 |
| Blue Sky | 2 | NT$100,000 | NT$300 | 20 | 53 |
| Flyer | 2 | NT$100,000 | NT$300 | 30 | 70 |
| Brightness | 3 | NT$110,000 | NT$300 | 32 | 56 |
| Glassy Metal | 3 | NT$110,000 | NT$300 | 11 | 66 |
| Culture Window | 3 | NT$120,000 | NT$300 | 70 | 70 |
| Forest City | 3 | NT$120,000 | NT$300 | 80 | 60 |
| Napoli Cafe | 3 | NT$122,000 | NT$300 | 52 | 60 |
| Show Time | 3 | NT$125,000 | NT$300 | 50 | 70 |
| Light Brown | 3 | NT$129,000 | NT$300 | 40 | 40 |
| Hollanel | 3 | NT$130,000 | NT$300 | 45 | 55 |
| Austria | 3 | NT$135,000 | NT$300 | 30 | 10 |
| Plant | 3 | NT$135,000 | NT$300 | 50 | 40 |
| St. Paul | 3 | NT$150,000 | NT$300 | 75 | 68 |
| Urban Glass | 3 | NT$150,000 | NT$300 | 2 | 95 |
| Light Orange | 3 | NT$168,000 | NT$300 | 60 | 60 |
| Mediterranean | 3 | NT$168,000 | NT$300 | 30 | 30 |
| Paris No.1 | 4 | NT$170,000 | NT$300 | 95 | 32 |
| Mansion Brick | 4 | NT$179,000 | NT$300 | 86 | 11 |
| Stone City | 4 | NT$230,000 | NT$300 | 85 | 60 |
| European Breeze | 4 | NT$250,000 | NT$300 | 85 | 90 |

**Entrances**

| Style | Stars | Price | Upkeep/mo | Luxury | Trend |
|---|---|---|---|---|---|
| Forest House | 0 | NT$30,000 | NT$300 | 18 | 22 |
| Red Fence | 0 | NT$32,000 | NT$300 | 28 | 22 |
| France Cafe | 1 | NT$35,000 | NT$300 | 35 | 30 |
| France Cafe | 1 | NT$37,000 | NT$300 | 45 | 20 |
| Big Gate | 2 | NT$40,000 | NT$300 | 57 | 32 |
| Mirrored Wall | 2 | NT$44,000 | NT$300 | 30 | 62 |
| Shining Mates | 2 | NT$48,000 | NT$300 | 28 | 70 |
| Elf Eyes | 3 | NT$60,000 | NT$300 | 50 | 52 |
| Auto Door-2 | 3 | NT$65,000 | NT$300 | 40 | 86 |
| Bright Stone | 3 | NT$65,000 | NT$300 | 83 | 6 |
| Sweet Heart | 3 | NT$65,000 | NT$300 | 62 | 62 |
| Placid | 3 | NT$75,000 | NT$300 | 78 | 32 |
| Placid | 4 | NT$85,000 | NT$300 | 95 | 42 |
| Pop Culture | 4 | NT$85,000 | NT$300 | 60 | 82 |
| Placid | 4 | NT$100,000 | NT$300 | 99 | 65 |

**Interior walls**

| Style | Stars | Price | Upkeep/mo | Luxury | Trend |
|---|---|---|---|---|---|
| P-2100 | 0 | NT$21,000 | NT$300 | 2 | 15 |
| Forest | 0 | NT$22,000 | NT$300 | 3 | 13 |
| Wayi Wall | 0 | NT$23,000 | NT$300 | 3 | 15 |
| P-3000 | 0 | NT$30,000 | NT$300 | 20 | 15 |
| W-2000 | 1 | NT$25,000 | NT$300 | 10 | 16 |
| Rock Wall | 1 | NT$30,000 | NT$300 | 20 | 13 |
| Waterfall | 1 | NT$35,000 | NT$300 | 20 | 20 |
| Simple Wood | 1 | NT$50,000 | NT$300 | 50 | 50 |
| Milky Wall | 1 | NT$51,000 | NT$300 | 30 | 58 |
| Cafe No.3 | 1 | NT$53,000 | NT$300 | 55 | 45 |
| WALLPAPER A2 | 2 | NT$40,000 | NT$300 | 20 | 40 |
| Flower City | 2 | NT$45,000 | NT$300 | 50 | 40 |
| Rome Love | 2 | NT$50,000 | NT$300 | 65 | 50 |
| Rose World | 2 | NT$60,000 | NT$300 | 30 | 80 |
| Cafe No.1 | 3 | NT$32,000 | NT$300 | 30 | 30 |
| Cool Gray | 3 | NT$36,000 | NT$300 | 2 | 51 |
| Summer White | 3 | NT$42,000 | NT$300 | 55 | 55 |
| Beach Stone | 3 | NT$50,000 | NT$300 | 40 | 60 |
| Gray Museum | 3 | NT$50,000 | NT$300 | 25 | 63 |
| Simple White | 3 | NT$50,000 | NT$300 | 48 | 60 |
| Green Forest | 3 | NT$52,000 | NT$300 | 46 | 54 |
| Light Metal | 3 | NT$52,000 | NT$300 | 3 | 63 |
| Stone Edge | 3 | NT$60,000 | NT$300 | 62 | 13 |
| Urban Choke | 3 | NT$72,000 | NT$300 | 30 | 63 |
| Brick No.1 | 3 | NT$73,000 | NT$300 | 70 | 63 |
| Classicism | 3 | NT$80,000 | NT$300 | 80 | 25 |
| Miller & Board | 3 | NT$81,000 | NT$300 | 3 | 75 |
| Geometry | 3 | NT$85,000 | NT$300 | 50 | 65 |
| Lovely | 3 | NT$95,000 | NT$300 | 85 | 65 |
| Tranquil Heart | 3 | NT$100,000 | NT$300 | 99 | 30 |
| Brown Orange | 3 | NT$120,000 | NT$300 | 76 | 71 |
| Orient Brown | 3 | NT$120,000 | NT$300 | 86 | 60 |
| Gray Arch | 3 | NT$129,000 | NT$300 | 95 | 2 |
| Romantic Tour | 4 | NT$110,000 | NT$300 | 45 | 99 |
| Fantasy Age | 4 | NT$125,000 | NT$300 | 90 | 90 |

**Floors**

| Style | Stars | Price | Upkeep/mo | Luxury | Trend |
|---|---|---|---|---|---|
| Dark Silhouette | 0 | NT$35,000 | NT$300 | 20 | 40 |
| Orange Silhouette | 0 | NT$35,000 | NT$300 | 20 | 40 |
| Fine Cream | 1 | NT$48,000 | NT$300 | 16 | 16 |
| Blue Wind | 1 | NT$49,000 | NT$300 | 43 | 35 |
| Brown Ground | 1 | NT$50,000 | NT$300 | 55 | 30 |
| Good Cream | 1 | NT$50,000 | NT$300 | 20 | 20 |
| Plain Wood | 1 | NT$70,000 | NT$300 | 50 | 50 |
| Plain Wood-2 | 1 | NT$70,000 | NT$300 | 50 | 50 |
| Cloud Stone | 2 | NT$69,000 | NT$300 | 60 | 20 |
| Porcelain | 2 | NT$70,000 | NT$300 | 53 | 42 |
| Brightness | 2 | NT$72,000 | NT$300 | 59 | 32 |
| Persian | 2 | NT$73,000 | NT$300 | 56 | 45 |
| Plaza Cloth | 2 | NT$75,000 | NT$300 | 40 | 50 |
| Light French | 2 | NT$80,000 | NT$300 | 36 | 76 |
| Green Green | 3 | NT$62,000 | NT$300 | 22 | 55 |
| Fog White | 3 | NT$63,000 | NT$300 | 21 | 53 |
| Cream Point | 3 | NT$65,000 | NT$300 | 28 | 64 |
| Cool Blue | 3 | NT$68,000 | NT$300 | 40 | 40 |
| Light Tree-2 | 3 | NT$70,000 | NT$300 | 33 | 52 |
| Scotch Carpet | 3 | NT$71,000 | NT$300 | 33 | 53 |
| Urban Tile | 3 | NT$72,000 | NT$300 | 36 | 55 |
| Light Tree-1 | 3 | NT$73,000 | NT$300 | 35 | 59 |
| Tile Tile | 3 | NT$79,000 | NT$300 | 21 | 76 |
| Little Stripe | 3 | NT$82,000 | NT$300 | 60 | 50 |
| Tile Stone | 3 | NT$85,000 | NT$300 | 65 | 23 |
| Tile Stone-2 | 3 | NT$89,000 | NT$300 | 70 | 20 |
| Wood Tiling | 3 | NT$92,000 | NT$300 | 45 | 60 |
| Tartan No.02 | 4 | NT$69,000 | NT$300 | 40 | 55 |
| Bronze Chip | 4 | NT$89,000 | NT$300 | 60 | 25 |
| Dark Flower | 4 | NT$93,000 | NT$300 | 40 | 85 |
| Marble | 4 | NT$130,000 | NT$300 | 90 | 9 |
| Stage | 4 | NT$140,000 | NT$300 | 60 | 99 |
| Velvet Ring | 4 | NT$140,000 | NT$300 | 95 | 2 |
| Carved Patterns | 4 | NT$150,000 | NT$300 | 80 | 90 |
| Velvet Coat | 4 | NT$150,000 | NT$300 | 98 | 5 |

Table sets: the 1x2 sets seat one; in most other names the last number is the number of seats ("No.4", "-4"). Two entrances are called France Cafe and three are called Placid: they are different designs with the same name in the original game.

---

*English edition: JWS, with Claude (Anthropic) as translator, reviewer and engineer.*
