import requests
from bs4 import BeautifulSoup
from googletrans import Translator

# Function to extract headers and translate
def extract_and_translate_headers(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    headers = []
    for i in range(1, 7):  # H1 to H6
        headers.extend(soup.find_all(f'h{i}'))
    
    translator = Translator()
    translated_headers = [translator.translate(header.get_text(), dest='es').text for header in headers]
    
    return translated_headers

# Function to save to HTML file
def save_to_html(headers, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write('<html><body>\n')
        for header in headers:
            file.write(f'<h1>{header}</h1>\n')  # Using h1 for simplicity
        file.write('</body></html>')

# Main execution
url = "https://example.com"  # Replace with the desired URL
translated_headers = extract_and_translate_headers(url)
save_to_html(translated_headers, 'translated_headers.html')