from pathlib import Path
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor
from pypdf import PdfReader
import shutil

ROOT=Path(__file__).resolve().parents[1]
DOC=ROOT/'docs'/'sources'
DOC.mkdir(parents=True,exist_ok=True)
URLS={
 'LAN8720A_DS00002165.pdf':'https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ProductDocuments/DataSheets/LAN8720A-LAN8720Ai-Data-Sheet-DS00002165.pdf',
 'ESP32-C3-MINI-1U_v2.2.pdf':'https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf',
 'AP63203_DS41326.pdf':'https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf',
 'AP63203_EVM.pdf':'https://www.diodes.com/assets/Evaluation-Boards/AP63203WU-EVM-User-Guide.pdf',
}
def download(item):
 name,url=item
 path=DOC/name
 if not path.exists():
  with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35) as r:
   data=r.read()
  assert data.startswith(b'%PDF'),name
  path.write_bytes(data)
 reader=PdfReader(path)
 text='\n'.join(f'===== PDF PAGE {i+1} =====\n'+p.extract_text() for i,p in enumerate(reader.pages))
 (DOC/(name+'.txt')).write_text(text,encoding='utf-8')
 return (name,len(reader.pages),len(path.read_bytes()))
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=4) as p:
  for r in p.map(download,URLS.items()):print(r,flush=True)
 source=Path(r'C:\Users\sc\AppData\Local\Temp\stm32c5a3_manual_comparison')
 for name in ['DS15137_STM32C5Axxx_Datasheet_Rev3.pdf','ES0677_C5A3_C593_C591_Errata.pdf']:
  shutil.copy2(source/name,DOC/name)
  shutil.copy2(source/(name+'.txt'),DOC/(name+'.txt'))
