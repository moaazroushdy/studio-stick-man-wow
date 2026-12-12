import React from 'react';
import {Composition, Still} from 'remotion';
import {Beat01} from './scenes/Beat01';
import {CharacterSheet} from './scenes/CharacterSheet';
import {DiamondsFilm} from './film/DiamondsFilm';
import beats from './beats.json';

const film = (beats as any).film;

export const Root: React.FC = () => (
  <>
    <Composition
      id="Beat01"
      component={Beat01}
      durationInFrames={Math.round(film.fps * 6)}
      fps={film.fps}
      width={film.width}
      height={film.height}
    />
    <Composition id="DiamondsFilm" component={DiamondsFilm} durationInFrames={960} fps={30} width={1080} height={1920} />
    <Still id="CharacterSheet" component={CharacterSheet} width={1920} height={1080} />
  </>
);
