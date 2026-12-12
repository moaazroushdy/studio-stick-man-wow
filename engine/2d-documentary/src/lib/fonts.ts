// The spec asks for an embedded font, not a font-loading promise that can hang a render tab.
// The file ships in public/fonts and is loaded once, with delayRender holding the frame until it
// is ready (and continuing anyway if it never loads, so a missing font is a fallback, not a hang).
import {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';

export const HAND = 'Caveat';

export function useHandFont(): boolean {
  const [ready, setReady] = useState(false);

  useEffect(() => {
    if (typeof document === 'undefined') {
      return;
    }
    if (document.fonts.check(`600 64px ${HAND}`)) {
      setReady(true);
      return;
    }
    const handle = delayRender('Caveat font');
    const face = new FontFace(HAND, `url(${staticFile('fonts/Caveat-SemiBold.ttf')})`, {weight: '600'});
    face
      .load()
      .then((loaded) => {
        document.fonts.add(loaded);
        setReady(true);
        continueRender(handle);
      })
      .catch(() => {
        // A missing font is not a failed render: the label falls back to the system sans.
        continueRender(handle);
      });
  }, []);

  return ready;
}
