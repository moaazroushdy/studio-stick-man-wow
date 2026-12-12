// Four stacked panels, one locked-off camera, one world.
//
// The panels are not four pictures: they are four shelves of the same 3D space, each with its own
// floor, its own rock face and its own light. That is the reason this film is worth building in the
// 3D engine at all - the depth and the cavern glow are real, not painted.

export const FILM = {width: 1080, height: 1920, fps: 30, seconds: 32} as const;

export const STAGE = {
  w: 12,
  h: 5.333,
  gap: 0.22,
  top: 2.4,
} as const;

export const stageTop = (i: number): number => STAGE.top - i * (STAGE.h + STAGE.gap);
export const stageCenterY = (i: number): number => stageTop(i) - STAGE.h / 2;

const totalH = 4 * STAGE.h + 3 * STAGE.gap;
export const CAMERA = {
  position: [0, STAGE.top - totalH / 2, totalH / (2 * Math.tan((22.5 * Math.PI) / 180))] as [
    number,
    number,
    number,
  ],
  target: [0, STAGE.top - totalH / 2, 0] as [number, number, number],
  fov: 45,
};

export const PANEL_W = FILM.width;
export const PANEL_H = FILM.height / 4;

// One locked-off camera per panel: the panel is 2.25:1, so a 40 degree vertical lens at 7.32 units
// frames a 12 x 5.33 stage exactly, with no crop and no push.
export const PANEL_CAMERA = {
  fov: 40,
  position: [0, 0, 7.32] as [number, number, number],
};

/** Where a panel sits on the finished frame, in pixels: four equal bands with dark dividers. */
export const panelBand = (i: number): {top: number; height: number} => ({
  top: (i * FILM.height) / 4,
  height: FILM.height / 4,
});
