import os
import json
import re
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timezone

CHANNELS_FILE = 'channels.txt'
PROXIES_FILE = 'proxies.json'
MAX_PROXIES = 50

# Регулярное выражение для поиска ссылок прокси
PROXY_REGEX = re.compile(r'https://t\.me/proxy\?server=[^&\s]+&port=\d+&secret=[^&\s]+')

def get_existing_proxies():
    if os.path.exists(PROXIES_FILE):
        with open(PROXIES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def parse_channel(channel):
    url = f"https://t.me/s/{channel}"
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Ошибка при парсинге {channel}: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    posts = soup.find_all('div', class_='tgme_widget_message_wrap')
    
    found_proxies = []
    for post in posts:
        link_tag = post.find('a', href=PROXY_REGEX)
        if link_tag:
            proxy_url = link_tag['href']
            time_tag = post.find('time', class_='time')
            
            # Получаем дату поста или текущее время
            if time_tag and 'datetime' in time_tag.attrs:
                date_str = time_tag['datetime']
            else:
                date_str = datetime.now(timezone.utc).isoformat()
            
            found_proxies.append({
                'url': proxy_url,
                'date': date_str,
                'channel': channel
            })
    return found_proxies

def main():
    if not os.path.exists(CHANNELS_FILE):
        print(f"Файл {CHANNELS_FILE} не найден. Создайте его.")
        return

    with open(CHANNELS_FILE, 'r', encoding='utf-8') as f:
        channels = [line.strip() for line in f if line.strip() and not line.startswith('#')]

    existing_proxies = get_existing_proxies()
    existing_urls = {p['url'] for p in existing_proxies}

    new_proxies = []
    for channel in channels:
        print(f"Парсинг канала: {channel}")
        proxies = parse_channel(channel)
        for p in proxies:
            if p['url'] not in existing_urls:
                new_proxies.append(p)
                existing_urls.add(p['url'])

    # Объединяем и сортируем по дате (новые сверху)
    all_proxies = existing_proxies + new_proxies
    all_proxies.sort(key=lambda x: x['date'], reverse=True)

    # Оставляем только MAX_PROXIES
    final_proxies = all_proxies[:MAX_PROXIES]

    with open(PROXIES_FILE, 'w', encoding='utf-8') as f:
        json.dump(final_proxies, f, indent=2, ensure_ascii=False)
    
    print(f"Успешно сохранено {len(final_proxies)} прокси в {PROXIES_FILE}")

if __name__ == '__main__':
    main()