// What the page may ask of the desktop app; in a browser `window.desktop` is missing.
import { contextBridge, ipcRenderer } from 'electron'

contextBridge.exposeInMainWorld('desktop', {
  savePdf: (name: string): Promise<boolean> => ipcRenderer.invoke('save-pdf', name),
  checkForUpdates: (): Promise<{ version: string; installable: boolean } | null> => ipcRenderer.invoke('check-for-updates'),
  installUpdate: (): Promise<void> => ipcRenderer.invoke('install-update'),
})
