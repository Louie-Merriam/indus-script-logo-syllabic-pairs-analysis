from bs4 import BeautifulSoup as bs
import requests
import pandas as pd

all_data = []

base_url = 'https://starlingdb.org/cgi-bin/response.cgi?root=config&morpho=0&basename=%5Cdata%5Cdrav%5Cdravet&first='

page_nums = [1, 21, 41, 61, 81, 101, 121, 141, 161, 181, 201, 221, 241, 261, 281, 301, 321, 341, 361, 381, 401, 421, 441, 461, 481, 501, 521, 541, 561, 581, 601, 621, 641, 661, 681, 701, 721, 741, 761, 781, 801, 821, 841, 861, 881, 901, 921, 941, 961, 981, 1001, 1021, 1041, 1061, 1081, 1101, 1121, 1141, 1161, 1181, 1201, 1221, 1241, 1261, 1281, 1301, 1321, 1341, 1361, 1381, 1401, 1421, 1441, 1461, 1481, 1501, 1521, 1541, 1561, 1581, 1601, 1621, 1641, 1661, 1681, 1701, 1721, 1741, 1761, 1781, 1801, 1821, 1841, 1861, 1881, 1901]

for page_number in page_nums:
    url = f'{base_url}{page_number}&off=prnum%2Btel%2Bkoga%2Bgnd%2Bndr%2Bbra%2Bnotes&text_proto=&method_proto=substring&ic_proto=on&ne_proto=on&text_meaning=&method_meaning=substring&ic_meaning=on&ne_meaning=on&text_sdr=&method_sdr=substring&ic_sdr=on&ne_sdr=on&text_tel=&method_tel=substring&ic_tel=on&text_koga=&method_koga=substring&ic_koga=on&text_gnd=&method_gnd=substring&ic_gnd=on&text_ndr=&method_ndr=substring&ic_ndr=on&text_bra=&method_bra=substring&ic_bra=on&text_notes=&method_notes=substring&ic_notes=on&text_any=&method_any=substring&ic_any=on&sort=proto'

    html = requests.get(url)
    x = bs(html.content, 'html.parser')

    span_elements = x.find_all('span', class_='unicode')

    texts_list = []
    for span in span_elements:
        text = span.get_text()
        texts_list.append(text)

    chunk_size = 3
    smaller_lists = []

    for i in range(0, len(texts_list), chunk_size):
        chunk = texts_list[i:i + chunk_size]
        smaller_lists.append(chunk)

    column_names = ['Proto-Dravidian', 'Meaning', 'Proto South-Dravidian']
    data = [dict(zip(column_names, sublist)) for sublist in smaller_lists]

    all_data.extend(data)

df = pd.DataFrame(all_data)

# Save the DataFrame to an Excel file with UTF-8 encoding
df.to_excel('dravidianevery.xlsx', encoding='utf-8')
