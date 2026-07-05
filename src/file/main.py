from urllib.parse import parse_qs, urlencode, urlparse

import requests

url = (
    "https://ts1.tc.mm.bing.net/th?id=OHR.FirefliesJapan_ZH-CN0071253415_3840x2160.avif"
)


url = urlparse(url)

print(url.query)

query = parse_qs(url.query)

print("query:id", query.get("id"))
print("query:urlencode", urlencode(query, doseq=True))


def downloadFile(filename: str, url: str):
    """
    下载文件
    """
    response = requests.get(url)
    # wb 模式 覆盖写入二进制文件
    with open(filename, "wb") as f:
        f.write(response.content)  # 将图片保存为本地文件


# downloadFile(
#     "./public/images/test.jpg",
#     "https://ts1.tc.mm.bing.net/th?id=OHR.FirefliesJapan_ZH-CN0071253415_3840x2160.avif",
# )
