// FILE IN WIX: Backend & Public  ->  backend  ->  birdList.web.js
// Saves each logged-in member's British Birding Guide tick list in the CMS collection "BirdTickLists".
// Only the member who is logged in can read or change their own list.

import { Permissions, webMethod } from 'wix-web-module';
import { currentMember } from 'wix-members-backend';
import wixData from 'wix-data';

const COLLECTION = 'BirdTickLists';
const DATE = /^\d{4}-\d{2}-\d{2}$/;
const BIRD_ID = /^[a-z-]{2,40}$/;

async function memberId() {
  const member = await currentMember.getMember();
  return member && member._id ? member._id : null;
}

async function findRow(id) {
  const res = await wixData.query(COLLECTION).eq('memberId', id).limit(1).find({ suppressAuth: true });
  return res.items[0] || null;
}

// Returns { birdId: "YYYY-MM-DD", ... } for the logged-in member ({} if they have no list yet).
export const getMyBirds = webMethod(Permissions.SiteMember, async () => {
  const id = await memberId();
  if (!id) return null;
  const row = await findRow(id);
  if (!row || !row.seen) return {};
  try { return JSON.parse(row.seen); } catch (e) { return {}; }
});

// Saves the whole list for the logged-in member.
export const saveMyBirds = webMethod(Permissions.SiteMember, async (seen) => {
  const id = await memberId();
  if (!id) return { ok: false };
  const clean = {};
  if (seen && typeof seen === 'object') {
    Object.keys(seen).slice(0, 400).forEach((k) => {
      if (BIRD_ID.test(k) && DATE.test(String(seen[k]))) clean[k] = String(seen[k]);
    });
  }
  const data = { memberId: id, seen: JSON.stringify(clean), count: Object.keys(clean).length, updated: new Date() };
  const row = await findRow(id);
  if (row) await wixData.update(COLLECTION, { ...row, ...data }, { suppressAuth: true });
  else await wixData.insert(COLLECTION, data, { suppressAuth: true });
  return { ok: true, count: data.count };
});
