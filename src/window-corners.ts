/**
 * Square corners for the windows of VS Code, with the public API of the Windows window manager.
 *
 * The windows belong to the main process of VS Code, which is the parent of the extension host.
 * https://learn.microsoft.com/windows/win32/api/dwmapi/ne-dwmapi-dwm_window_corner_preference
 */
const DWMWA_WINDOW_CORNER_PREFERENCE = 33;
const DWMWCP_DONOTROUND = 1;
/** Electron gives this value to the windows that draw their own title bar. */
const DWMWCP_ROUND = 2;

/** The class of the windows that Chromium creates. */
const WINDOW_CLASS = 'Chrome_WidgetWin_1';

/** A limit for the search, because windows can change their order during the search. */
const MAX_WINDOWS = 1000;

export type SetCorners = (square: boolean) => void;

/**
 * Load the Windows functions. Returns `undefined` on systems that do not have round corners, and
 * on computers with a processor for which this extension has no native module.
 */
export async function loadWindowCorners(): Promise<SetCorners | undefined> {
  if (process.platform !== 'win32' || process.arch !== 'x64') {
    return undefined;
  }
  const { default: koffi } = await import('koffi');
  const user32 = koffi.load('user32.dll');
  const dwmapi = koffi.load('dwmapi.dll');
  const findWindow = user32.func(
    'intptr_t __stdcall FindWindowExW(intptr_t parent, intptr_t after, str16 class, str16 title)',
  );
  const getProcess = user32.func(
    'uint32_t __stdcall GetWindowThreadProcessId(intptr_t window, _Out_ uint32_t *process)',
  );
  const setAttribute = dwmapi.func(
    'int32_t __stdcall DwmSetWindowAttribute(intptr_t window, uint32_t attribute, const uint32_t *value, uint32_t size)',
  );

  return (square) => {
    const value = [square ? DWMWCP_DONOTROUND : DWMWCP_ROUND];
    let window: number | bigint = 0;
    for (let i = 0; i < MAX_WINDOWS; i++) {
      window = findWindow(0, window, WINDOW_CLASS, null);
      if (!window) {
        return;
      }
      const owner = [0];
      getProcess(window, owner);
      if (owner[0] === process.ppid) {
        // Windows 10 does not know this attribute and returns an error. It has no round corners.
        setAttribute(window, DWMWA_WINDOW_CORNER_PREFERENCE, value, 4);
      }
    }
  };
}
