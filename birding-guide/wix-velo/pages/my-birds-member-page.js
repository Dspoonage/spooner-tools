// FILE IN WIX: the page code of the "My Birds" page in your Members Area.
// The Embed HTML element on that page must have the ID  birdGuide  (same embed code as the guide page).

import { connectBirdGuide } from 'public/birdGuideHost';

$w.onReady(function () {
  connectBirdGuide($w('#birdGuide'), 'mybirds');
});
