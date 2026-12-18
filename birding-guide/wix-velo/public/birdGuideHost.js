// FILE IN WIX: Backend & Public  ->  public  ->  birdGuideHost.js
// Connects a British Birding Guide embed (Embed HTML element) to the member's saved tick list.
// Used by the guide page ("guide" mode) and the member area "My Birds" page ("mybirds" mode).

import { currentMember, authentication } from 'wix-members-frontend';
import { getMyBirds, saveMyBirds } from 'backend/birdList.web';

export function connectBirdGuide(embed, mode) {
  let saveTimer = null;

  async function sendMember() {
    const member = await currentMember.getMember();
    if (!member) {
      embed.postMessage({ source: 'sp-birds-host', type: 'member', loggedIn: false, mode });
      return;
    }
    let seen = {};
    try { seen = (await getMyBirds()) || {}; } catch (e) { console.error('Could not load tick list', e); }
    const name = (member.profile && member.profile.nickname) || '';
    embed.postMessage({ source: 'sp-birds-host', type: 'member', loggedIn: true, seen, name, mode });
  }

  embed.onMessage((event) => {
    const d = event.data;
    if (!d || d.source !== 'sp-birds') return;
    if (d.type === 'ready') sendMember();
    if (d.type === 'login') authentication.promptLogin({ mode: 'login' });
    if (d.type === 'save') {
      clearTimeout(saveTimer);                      // wait until ticking stops for a moment
      saveTimer = setTimeout(() => {
        saveMyBirds(d.seen).catch((e) => console.error('Could not save tick list', e));
      }, 800);
    }
  });

  authentication.onLogin(() => sendMember());
}
