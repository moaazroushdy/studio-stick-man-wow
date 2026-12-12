import {Config} from '@remotion/cli/config';

// A deterministic frame, not a video editor's preview: JPEG frames, one tab, no parallelism
// (a cloud box with one core gains nothing from a second tab and loses the memory).
Config.setVideoImageFormat('jpeg');
Config.setConcurrency(1);
Config.setOverwriteOutput(true);
