from odf import text, teletype
from odf.opendocument import load
import os

def convert_odt_to_txt(odt_file_path, txt_output_path):
    print(f"正在讀取檔案：{odt_file_path}...")
    
    # 1. 載入 ODT 檔案
    odt_doc = load(odt_file_path)
    
    # 2. 抓取所有段落 (text:p)
    # ODT 的結構中，每一個 text:p 通常代表一個換行單位
    all_paragraphs = odt_doc.getElementsByType(text.P)
    
    print(f"偵測到 {len(all_paragraphs)} 個段落，開始轉換...")
    
    # 3. 提取文字並處理換行
    with open(txt_output_path, "w", encoding="utf-8") as f:
        for p in all_paragraphs:
            # extractText 會遞迴抓取該段落內所有文字（包含粗體、連結等）
            content = teletype.extractText(p)
            # 寫入文字並補上換行
            f.write(content + "\n")
            
    print(f"轉換完成！檔案已儲存至：{txt_output_path}")

# --- 執行處 ---
input_odt = "data/e-dictionary_modified/雅美語_依詞項符號排序（單欄）.odt"
output_txt = "data/e-dictionary_txt/yami_dict.txt"

if __name__ == "__main__":
    if os.path.exists(input_odt):
        convert_odt_to_txt(input_odt, output_txt)
    else:
        print("找不到來源 ODT 檔案，請檢查檔名。")