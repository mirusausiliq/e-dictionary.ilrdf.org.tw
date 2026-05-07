import re
import json

def convert_txt_to_json(input_txt, output_json):
    with open(input_txt, 'r', encoding='utf-8') as f:
        # 讀取全文
        content = f.read()

    # 1. 根據「兩個或以上的換行」切分詞條區塊
    # 這樣可以確保每個 block 包含一個單字及其所有標籤
    blocks = re.split(r'\n\s*\n', content)
    
    dictionary_data = []

    for block in blocks:
        block = block.strip()
        # 跳過不含標籤的雜訊區塊（例如行政資訊或頁碼）
        if '[解釋' not in block and '[變體' not in block:
            continue
            
        entry = {}
        
        # 2. 分離「詞項行」與「內容區塊」
        # 區塊的第一行通常是單詞（可能包含詞根）
        lines = [l.strip() for l in block.split('\n') if l.strip()]
        if not lines:
            continue
            
        header = lines[0]
        
        # 3. 解析詞項 (Word) 與 詞根 (Root)
        if '詞根：' in header:
            # 支援 "單詞  詞根：XX" 格式
            parts = re.split(r'\s*詞根：\s*', header)
            entry['word'] = parts[0].strip()
            entry['root'] = parts[1].strip() if len(parts) > 1 else None
        else:
            entry['word'] = header
            entry['root'] = None

        # 4. 提取區塊內所有的 [標籤：內容]
        # 將剩下的行合併成一個字串處理，防止標籤內容跨行導致漏抓
        body_content = " ".join(lines[1:])
        
        # 使用 Regex 抓取所有 [欄位：內容]
        tags = re.findall(r'\[([^：]+)：([^\]]*)\]', body_content)
        
        # 準備存放細節（解釋與例句）的字典
        details = {}
        
        for tag, val in tags:
            tag = tag.strip()
            val = val.strip()
            
            # 分類邏輯：
            # 如果是 解釋N 或 例句N，放進 details 字典
            if re.match(r'^(解釋|例句)\d+', tag):
                details[tag] = val
            else:
                # 其他欄位（變體、構詞、範疇等）直接放主層級
                entry[tag] = val
        
        entry['details'] = details
        
        # 只有在有抓到單詞的情況下才加入列表
        if entry.get('word'):
            dictionary_data.append(entry)

    # 5. 寫入 JSON 檔案
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(dictionary_data, f, ensure_ascii=False, indent=4)

    return len(dictionary_data)

# --- 執行處 ---
if __name__ == "__main__":
    language = "yami"
    input_file = f"data/e-dictionary_txt/{language}_dict.txt"  # 您的 txt 檔名
    output_file = f"data/json/{language}_dict.json"
    
    try:
        total = convert_txt_to_json(input_file, output_file)
        print(f"🎉 轉換成功！")
        print(f"總共處理了 {total} 筆詞條。")
        print(f"結果已儲存至：{output_file}")
    except FileNotFoundError:
        print(f"找不到檔案 {input_file}，請確認檔案路徑是否正確。")