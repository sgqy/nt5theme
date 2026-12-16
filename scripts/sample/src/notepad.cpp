// notepad.cpp : the main window of a small text editor.
#include <windows.h>
#include "resource.h"

#define MAX_TITLE 64

namespace editor {

/* The state of one open document. */
class Document {
public:
    explicit Document(const wchar_t* path) : m_path(path), m_dirty(false) {}
    bool IsDirty() const { return m_dirty; }

private:
    const wchar_t* m_path;
    bool m_dirty;
};

}  // namespace editor

static const TCHAR g_className[] = TEXT("NotepadClass");

LRESULT CALLBACK WndProc(HWND hWnd, UINT message, WPARAM wParam, LPARAM lParam)
{
    switch (message) {
    case WM_DESTROY:
        PostQuitMessage(0);
        return 0;
    }
    return DefWindowProc(hWnd, message, wParam, lParam);
}

int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE, LPSTR lpCmdLine, int nCmdShow)
{
    WNDCLASS wc = { 0 };
    wc.lpfnWndProc = WndProc;
    wc.hInstance = hInstance;
    wc.hbrBackground = (HBRUSH)(COLOR_WINDOW + 1);
    wc.lpszClassName = g_className;
    if (!RegisterClass(&wc))
        return 1;

    HWND hWnd = CreateWindow(g_className, TEXT("Untitled - Notepad"), WS_OVERLAPPEDWINDOW,
                             CW_USEDEFAULT, 0, 640, 480, NULL, NULL, hInstance, NULL);
    ShowWindow(hWnd, nCmdShow);

    MSG msg;
    while (GetMessage(&msg, NULL, 0, 0) > 0) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    return (int)msg.wParam;
}
