# Saving tick lists to members' accounts (Wix Studio)

Takes about 10 minutes. Everything happens in the Wix Studio editor.

## 1. Turn on code
Wix Studio editor → left bar → **Code** icon `{ }` → **Start Coding** (if asked).

## 2. Create the collection
1. Left bar → **CMS** → **Create collection** → name it exactly `BirdTickLists` → choose *Multiple items* → Create.
2. Add these fields (**Manage fields** → **Add field**). The *Field ID* must match exactly:
   | Field name | Field ID   | Type      |
   |------------|------------|-----------|
   | Member ID  | memberId   | Text      |
   | Seen       | seen       | Text      |
   | Count      | count      | Number    |
   | Updated    | updated    | Date and time |
3. **Permissions** (the collection's ⋮ menu → *Permissions & privacy*): set everything to **Admin** only.
   The site code saves each member's own row for them, so visitors never touch the collection directly.

## 3. Add the code files
In the **Code** panel:
1. Under **Backend**, add a new web module file called `birdList.web.js`. Replace its contents with `backend/birdList.web.js`.
2. Under **Public**, add a new file called `birdGuideHost.js`. Replace its contents with `public/birdGuideHost.js`.

## 4. The guide page
1. Open the page with the Birding Guide. Replace the Embed HTML code with **British Birding Guide v4 (hosted).html**.
2. Select the Embed element → in the Code panel's **Properties & Events**, set its ID to `birdGuide`.
3. Open that page's code (bottom of the editor) and replace it with `pages/birding-guide-page.js`.

## 5. The "My Birds" member page
1. Left bar → **Pages** → **Member Pages** → **+ Add page** → blank page → name it **My Birds**.
   Make sure it's set to *Private* (only the member can see it).
2. Add an **Embed HTML** element (Add → Embed code → Embed HTML), paste the same **v4** code, size it about 1200px tall,
   and set its ID to `birdGuide`.
3. Replace that page's code with `pages/my-birds-member-page.js`.
   This page opens straight on the tick list, titled "My birds".

## 6. Publish and test
Member logins only work on the **published** site, not in Preview.
Log in as a member, tick a bird, then open your site on another device or browser and log in. The tick should be there.
Birds a visitor ticked before logging in are added to their account when they log in.
