"""Capture the aggregate-only HTML with installed Chrome/Edge, without a server."""
import os
import struct
import subprocess
import time
from pathlib import Path
from analyze import WORK


def main():
    roots=[Path(os.environ.get('PROGRAMFILES',r'C:\Program Files')),
           Path(os.environ.get('PROGRAMFILES(X86)',r'C:\Program Files (x86)'))]
    candidates=[root/tail for root in roots for tail in
                ['Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe']]
    browser=next((p for p in candidates if p.exists()),None)
    if browser is None:
        raise SystemExit('Install Chrome or Edge to capture dashboard.png; HTML is already usable offline.')
    private=WORK/'.private';private.mkdir(exist_ok=True)
    target=private/'dashboard-render.png'
    if target.exists():target.unlink()
    command=[str(browser),'--headless=new','--disable-gpu','--disable-background-networking',
             '--hide-scrollbars','--no-first-run','--no-default-browser-check',
             f'--user-data-dir={private/"chrome-render"}',f'--screenshot={target}',
             '--window-size=1440,2180','--force-device-scale-factor=1',
             (WORK/'dashboard'/'dashboard.html').as_uri()]
    result=subprocess.run(command,capture_output=True,timeout=45)
    deadline=time.monotonic()+15
    while not target.exists() and time.monotonic()<deadline:
        time.sleep(.2)
    if not target.exists():
        raise SystemExit('Browser capture failed. In restricted environments it may require permission to run Chrome.\n'+result.stderr.decode('utf-8',errors='replace')[-2000:])
    data=target.read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    dimensions=struct.unpack('>II',data[16:24])
    assert dimensions==(1440,2180),dimensions
    final=WORK/'dashboard'/'dashboard.png'
    final.write_bytes(data)
    print(f'Saved {final} ({dimensions[0]} x {dimensions[1]})')


if __name__=='__main__':main()
