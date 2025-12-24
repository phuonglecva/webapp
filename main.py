import httpx
import requests
from fastapi import HTTPException

def fetch_image_as_base64(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        import base64
        return base64.b64encode(response.content).decode('utf-8')
    except Exception as e:
        print(f"Error fetching image from {url}: {e}")
        return None
    
def search_douyin(keyword, offset=0):
    url = f"https://www.douyin.com/aweme/v1/web/general/search/single/?device_platform=webapp&aid=6383&channel=channel_pc_web&update_version_code=170400&pc_client_type=1&pc_libra_divert=Windows&support_h265=1&support_dash=1&cpu_core_num=32&cookie_enabled=true&screen_width=1715&screen_height=965&browser_language=vi&browser_platform=Win32&browser_name=Chrome&browser_version=143.0.0.0&browser_online=true&engine_name=Blink&engine_version=143.0.0.0&os_name=Windows&os_version=10&device_memory=8&platform=PC&downlink=10&effective_type=4g&round_trip_time=100&webid=7550928836910892559&uifid=05e13338fddfba3e77d97bdae5b40c997761c402860e341151ba0aeaadef0405db52d88d259a83ccbc7334f922053083dff6fd5b548408d98a49d9bd4f6ce34d0fb4e20d65863a522dc709a261c26eb6c86827fe9b3e0cedf283b59d5912f7ae812f3a16a43eec20be1aae2d2eab2ccef318b12d6936f741bff48397e94e6969168d70b7c13fd9b059c310faf74e5a5557cae391765fb1be878b819365b2e208&search_channel=aweme_general&enable_history=1&keyword={keyword}&search_source=normal_search&query_correct_type=1&is_filter_search=0&from_group_id=7582542272978357550&disable_rs=1&offset={offset}&count=25&need_filter_settings=0&list_type=single&search_id=20251222152121AB8EC924B7FF0FDD910E&version_code=190600&version_name=19.6.0&msToken=TvoCtCobn_WQJrPI8NCF0X_BO5OrTUUcZ284aCp944HSRrSUqNwtOeeyBhxw0JELorfhHSOwLnJEAZnTyP1DNjDjVk_TDrX0rb7YePdfPQddDexkIVm8v3eh1Y_Qo21CiQAuu6Xvy7ailihIQmj-Op4KBM4IJI-FRAbzro05AkGg2ylTlCdWqbA%3D&a_bogus=D74nDqyimpAjFdKGmCxbHINlJqElNTSydlT2bz2PtNORcXMarRNYKra8cxKuTAOvFbpsweA7pdslYnxb0GXhZKHpFmpDSq4yztdCIg6oMZ7vG4v2XN6iSESEwk-c8u4T%2FAIjNxiXXzlo16cVZNnEWCPytCexBWm%2F0NavpaWlSxgQ6aiY6pjUtj%3D%3D"
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'vi,en-US;q=0.9,en;q=0.8',
        'dnt': '1',
        'priority': 'u=1, i',
        'referer': f'https://www.douyin.com/root/search/{keyword}?aid=9162f466-7860-42a2-af74-56b9d33175d1&type=general',
        'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'uifid': '05e13338fddfba3e77d97bdae5b40c997761c402860e341151ba0aeaadef0405db52d88d259a83ccbc7334f922053083dff6fd5b548408d98a49d9bd4f6ce34d0fb4e20d65863a522dc709a261c26eb6c86827fe9b3e0cedf283b59d5912f7ae812f3a16a43eec20be1aae2d2eab2ccef318b12d6936f741bff48397e94e6969168d70b7c13fd9b059c310faf74e5a5557cae391765fb1be878b819365b2e208',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
        'Cookie': 'enter_pc_once=1; UIFID_TEMP=05e13338fddfba3e77d97bdae5b40c997761c402860e341151ba0aeaadef04059287cec6f4023982d7593533104325f4837868bbe011e77280d7e3590480522c06f92f18b3308aebb06c45f19bc54df2; hevc_supported=true; fpk1=U2FsdGVkX18yT09RskmnYOeo2vw7j/EH7Rb4FkPNJ2EMq+atd+DI3IVchCGf/L72SuDhz9L6Pwh+BGnacvnQMA==; fpk2=a3f57bbe21c4e30379228ad7788f224d; odin_tt=09c72f20c36fa0dd8db1d603e5297381399ab8e0068fe9ab07ebee6750105b7ad2d41b60b632252b813caff70248da258672f7bbc3ed9781d250edacb8bb9a3f2a3e13557fb64e33fa9e798ffce73a3a; xgplayer_user_id=485072853312; xgplayer_device_id=72561081446; UIFID=05e13338fddfba3e77d97bdae5b40c997761c402860e341151ba0aeaadef0405db52d88d259a83ccbc7334f922053083dff6fd5b548408d98a49d9bd4f6ce34d0fb4e20d65863a522dc709a261c26eb6c86827fe9b3e0cedf283b59d5912f7ae812f3a16a43eec20be1aae2d2eab2ccef318b12d6936f741bff48397e94e6969168d70b7c13fd9b059c310faf74e5a5557cae391765fb1be878b819365b2e208; SEARCH_RESULT_LIST_TYPE=%22single%22; _tea_utm_cache_6383={%22utm_source%22:%22chatgpt.com%22}; _tea_utm_cache_1128={%22utm_source%22:%22chatgpt.com%22}; s_v_web_id=verify_mj17dwhw_n6OPIHi0_OogQ_426T_B4EJ_SCsBY7akGGH0; SEARCH_UN_LOGIN_PV_CURR_DAY=%7B%22date%22%3A1765443205329%2C%22count%22%3A4%7D; is_dash_user=1; dy_swidth=1715; dy_sheight=965; passport_csrf_token=e59b8f010dc79da0cd18c449dc08b6ec; passport_csrf_token_default=e59b8f010dc79da0cd18c449dc08b6ec; __security_mc_1_s_sdk_crypt_sdk=0e28fc82-4c02-9ca0; bd_ticket_guard_client_web_domain=2; my_rd=2; gd_random=eyJtYXRjaCI6dHJ1ZSwicGVyY2VudCI6MC4xNzE4MDA4NjMyMTE2OTczfQ==.tYPrpgYkJC/mzqeJmRDG7W5RNBewyXOab59Xy4BmAuc=; _tea_utm_cache_1243=undefined; MONITOR_WEB_ID=fbc45751-39e7-4564-b582-ef315d95968f; strategyABtestKey=%221766371395.66%22; dy-i18n=%22en%22; download_guide=%223%2F20251221%2F1%22; theme=%22dark%22; manual_theme=%22dark%22; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Afalse%2C%22volume%22%3A0.094%7D; __ac_nonce=06948ea7e005eb9d64b9; __ac_signature=_02B4Z6wo00f01EQAZLwAAIDBihDyrWy-1ZhEIGAAAHhQb8; csrf_session_id=f1bf8203f5c94344a2ed13a0e8bfc919; douyin.com; xg_device_score=8.192603493513843; device_web_cpu_core=32; device_web_memory_size=8; architecture=amd64; bit_env=3Kail9D9TiBcmr4nXOySu3vXHHv6UP6NXVr_0BdZcJbhN_3SwsAo3COQc7MNc4twfjtqQoPHBuV19vATHpi4x46T2qJ9r2eyWcEl9zzNuOBSXAW6ALI_hOAbwLF9XD3-98g-xPjjEKTLKNwcGtgWnft2DOZNHl7sbTsbvbna4b1wcL46A5YZdxKiDnngNK7Y9l2JY-5PAwr5j0wKJEaFzIVcQCh48X6__bxwFk2bWlO_Pm3182LeiZfR63POCH0hE5hdYdbLkPYvxPlQVQ5J2kqmK3Ty0RocoV50a2QfFFTEwoG6rsh75AxOrIzY42LIVgU_qtv4ghdDMEeq_i1mkyKq2X8fKxFhxrm9Qk_DtaARY19oIWoCIHrixE_HQlVnYFoPe4pukW_A6zKWSVWCn70XJjnQ-iGR2Z3WOmBAKwz3A6drMnoaxRxoNosRzo4teMN5T3KZJwz4fm_jbdo-u3GEn8gxr1e9GISBroH6_lLTWjbg2YGQiIuDUPQbMqSX; gulu_source_res=eyJwX2luIjoiMzRlYjBiNWI5YTNlY2RkMjY3ZGQzOTBkNjhjMjk1MGIzMjY2YmUyMDc3MWViYmZlMTIzNDM4ZDMxZmNkYTVjOCJ9; passport_auth_mix_state=jdyyctvtdh8gcjrje7fpchtmrdaibrj27g8z5h1t5jfd43lk; IsDouyinActive=true; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1715%2C%5C%22screen_height%5C%22%3A965%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A32%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; stream_player_status_params=%22%7B%5C%22is_auto_play%5C%22%3A1%2C%5C%22is_full_screen%5C%22%3A0%2C%5C%22is_full_webscreen%5C%22%3A0%2C%5C%22is_mute%5C%22%3A0%2C%5C%22is_speed%5C%22%3A1%2C%5C%22is_visible%5C%22%3A1%7D%22; ttwid=1%7CWSVavJCRwLZ85zZSre95Ch8LGWFX1fuRn8zFzY2UQsA%7C1766388074%7C56a8d0e827d28ee7d28dd2a0bfe0b885507a76dab6d796a75cde8380c33b4362; biz_trace_id=f2e815f4; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCTlBMVXZUL3hJcEJiTE9GUUZZTzBaYVFsRmE2S2ZoZDRuRVZtOCs2elYxeW8xcW1ES2hydTI0bkl1RWF3WVJaNFFDMDJxOE5hcGowUmJ2QUR5QWNMSzg9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; home_can_add_dy_2_desktop=%221%22; bd_ticket_guard_client_data_v2=eyJyZWVfcHVibGljX2tleSI6IkJOUExVdlQveElwQmJMT0ZRRllPMFphUWxGYTZLZmhkNG5FVm04KzZ6VjF5bzFxbURLaHJ1MjRuSXVFYXdZUlo0UUMwMnE4TmFwajBSYnZBRHlBY0xLOD0iLCJyZXFfY29udGVudCI6InNlY190cyIsInJlcV9zaWduIjoiWmtETU41TExUdGRoSVZWM1hkU2pZSHF4TFhDcVduTE1iWlpTdnFsQjJ1ST0iLCJzZWNfdHMiOiIjT29xbEcxeGR4amVRQUVzNTlhM2xwcnd0ajB0bFNHRUozQndSMXpvMUlwMGtJbWVZek1aMGNtbHBjWVF0In0%3D'
    }


    # update keyword in url
    response = requests.get(url, headers=headers)

    if "data" not in response.json():
        return []
    videos = response.json()["data"]
    # log to file
    import json
    with open("debug_douyin_search.json", "w", encoding="utf-8") as f:
        json.dump(response.json(), f, ensure_ascii=False, indent=4)
    result = []

    for video in videos:
        try:
            cover_url = video["aweme_info"]["video"]["cover"]["url_list"][0]
            # download and convert to base64

            
            video_info = {
                "desc": video["aweme_info"]["desc"],
                "author": video["aweme_info"]["author"]["nickname"],
                "video_url": video["aweme_info"]["video"]["play_addr"]["url_list"][0],
                "statistics": video["aweme_info"]["statistics"],
                "cover_url": video["aweme_info"]["video"]["cover"]["url_list"][0],   
            }
            result.append(video_info)
        except Exception as e:
            print(f"Error extracting video info: {e}. video data: {video}")
    return result

def search_douyin_by_keyword_offset_limit(keyword, offset=0, limit=10):
    results = []
    while len(results) < limit:
        batch = search_douyin(keyword, offset=offset)
        if not batch:
            break
        results.extend(batch)
        offset += len(batch)

    return results[:limit]

# translate keyword to chinese
from deep_translator import GoogleTranslator
import urllib.parse

translator = GoogleTranslator(source='auto', target='zh-CN')

import fastapi

app = fastapi.FastAPI()

# write an endpoint to search and return top 10 results
# add cache with lru_cache
# CORS middleware

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from functools import lru_cache
cache = lru_cache(maxsize=128)
from fastapi.responses import StreamingResponse
import httpx
from fastapi import Request

vietnam_translator = GoogleTranslator(source='auto', target='vi')

@app.get("/api/video/proxy")
async def video_proxy(url: str, request: Request):
    range_header = request.headers.get("range")

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Referer": "https://www.douyin.com/",
        "Origin": "https://www.douyin.com",
    }
    if range_header:
        headers["Range"] = range_header

    timeout = httpx.Timeout(30.0, connect=10.0)
    client = httpx.AsyncClient(timeout=timeout, follow_redirects=True)

    # Create the stream context manager
    stream_cm = client.stream("GET", url, headers=headers)
    r = await stream_cm.__aenter__()  # keep it open!

    # Handle errors before returning StreamingResponse
    if r.status_code in (401, 403):
        await stream_cm.__aexit__(None, None, None)
        await client.aclose()
        raise HTTPException(status_code=403, detail="Upstream blocked (403). URL expired or headers/cookies needed.")

    if r.status_code >= 400:
        await stream_cm.__aexit__(None, None, None)
        await client.aclose()
        raise HTTPException(status_code=r.status_code, detail=f"Upstream error: {r.status_code}")

    # Pass-through headers important for video playback/seek
    passthrough = {}
    for h in ["content-type", "content-length", "accept-ranges", "content-range"]:
        if h in r.headers:
            passthrough[h] = r.headers[h]

    async def streamer():
        try:
            async for chunk in r.aiter_bytes():
                yield chunk
        finally:
            # Ensure upstream stream and client are closed after response finishes
            await stream_cm.__aexit__(None, None, None)
            await client.aclose()

    return StreamingResponse(
        streamer(),
        status_code=r.status_code,
        headers=passthrough,
        media_type=r.headers.get("content-type", "video/mp4"),
    )

@app.get("/search_douyin")
@cache
def api_search_douyin(q: str):
    keyword = translator.translate(q)
    keyword = urllib.parse.quote(keyword)

    total = []
    offset = 0
    while True:
        results = search_douyin(keyword, offset=offset)
        if len(results) == 0:
            break

        total.extend(results)
        offset += len(results)

        if len(total) >= 10:
            break

    total = sorted(total, key=lambda x: x["statistics"].get("digg_count", 0), reverse=True)
    return total[:10]


@app.get("/search_douyin_v2")
@cache
def api_search_douyin_v2(q: str, offset: int = 0, limit: int = 10):
    keyword = translator.translate(q)
    keyword = urllib.parse.quote(keyword)

    results = search_douyin_by_keyword_offset_limit(keyword, offset=offset, limit=limit)
    results = sorted(results, key=lambda x: x["statistics"].get("digg_count", 0), reverse=True)
    
    # for item in results:
    #     translated = vietnam_translator.translate(item['desc'])
    #     item['desc'] = f"{item['desc']} ({translated})"
    return results

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)