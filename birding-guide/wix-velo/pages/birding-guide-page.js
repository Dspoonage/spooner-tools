// FILE IN WIX: the page code of the page that holds the British Birding Guide.
// The Embed HTML element on that page must have the ID  birdGuide

import { connectBirdGuide } from 'public/birdGuideHost';

$w.onReady(function () {
  connectBirdGuide($w('#birdGuide'), 'guide');
});
