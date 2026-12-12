import json
from pathlib import Path
import time

base_dir = Path(__file__).resolve().parent

filename = input("dosya adını yazınız: ").strip()

file_path = base_dir / filename

try:
  with open(file_path,"r",encoding="utf-8") as file:
    data = json.load(file)
  
  
  A = set(data["liste1"])
  B = set(data["liste2"])

  start = time.perf_counter()
  union = A | B
  union_time = time.perf_counter() - start
  
  start = time.perf_counter()
  intersection = A & B
  intersection_time = time.perf_counter() - start
  
  start = time.perf_counter()
  difference_ab = A - B
  difference_ab_time = time.perf_counter() - start
  
  start = time.perf_counter()
  difference_ba = B - A
  difference_ba_time = time.perf_counter() - start
  
  results = {
  "union": {
    "operation_result":sorted(union),
    "operation_time": union_time
    },
  "intersection": {
    "operation_result": sorted(intersection),
    "operation_time": intersection_time
  },
  "difference_ab": {
    "operation_result": sorted(difference_ab),
    "operation_time": difference_ab_time
  },
  "difference_ba": {
    "operation_result": sorted(difference_ba),
    "operation_time": difference_ba_time
  }
    }
  output_file_path = base_dir / "output.json"
  with open(output_file_path, "w", encoding="utf-8") as file:
    json.dump(results,file,indent=4)
  print(f"sonuçlar 'output.json' dosyasına yazıldı ", results)
  
    
except FileNotFoundError:
  print(f"Hata: '{filename}' isimli bir dosya bulunmuyor.")
except json.JSONDecodeError:
  print(f"Hata: '{filename}' bir json dosyası değil")
except KeyError as e:
  print(f"Hata: JSON dosyasında {e} anahtarı bulunamadı")
except TypeError:
  print(f"Hata: listeler sadece sayılardan oluşmalıdır")