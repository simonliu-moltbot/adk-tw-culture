import requests
import json
from typing import List, Optional

def get_cultural_events(city: str = None, keyword: str = None) -> str:
    """
    搜尋台灣的藝文活動與展覽資訊 (Ministry of Culture Open Data).
    
    Args:
        city: 城市名稱過濾 (例如: "臺北", "台中", "高雄"). 若為 None 則不限.
        keyword: 關鍵字搜尋 (活動名稱或地點).
        
    Returns:
        包含活動名稱、時間、地點的列表字串.
    """
    # Category 6 = 展覽 (Exhibitions)
    url = "https://cloud.culture.tw/frontsite/trans/SearchShowAction.do?method=doFindTypeJ&category=6"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        return f"無法取得資料: {str(e)}"

    results = []
    count = 0
    limit = 10  # Avoid huge prompt context

    for event in data:
        title = event.get('title', '未命名活動')
        show_infos = event.get('showInfo', [])
        
        # Skip if no show info
        if not show_infos:
            continue

        # Filter logic
        match_city = False
        match_keyword = False
        
        # Check keyword in title
        if keyword:
            if keyword in title:
                match_keyword = True
        else:
            match_keyword = True # No keyword = match all

        valid_shows = []
        for info in show_infos:
            loc = info.get('location', '')
            loc_name = info.get('locationName', '')
            time = info.get('time', '')
            
            # Check city
            if city:
                if (city in loc) or (city in loc_name):
                    match_city = True
                    valid_shows.append(f"- 時間: {time}\n  - 地點: {loc_name} ({loc})")
            else:
                match_city = True
                valid_shows.append(f"- 時間: {time}\n  - 地點: {loc_name} ({loc})")
        
        # Keyword check in location if not in title
        if keyword and not match_keyword:
            for info in show_infos:
                if keyword in info.get('location', '') or keyword in info.get('locationName', ''):
                    match_keyword = True
                    break

        if match_city and match_keyword and valid_shows:
            # Add to results
            event_str = f"🎨 {title}\n" + "\n".join(valid_shows)
            results.append(event_str)
            count += 1
            
        if count >= limit:
            break
    
    if not results:
        return "找不到符合條件的展覽或活動。請嘗試放寬搜尋條件 (例如只查城市)。"
        
    return "\n\n".join(results)
