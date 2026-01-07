import unittest
from crawl import (
  normalize_url,
  get_h1_from_html,
  get_first_paragraph_from_html,
  get_urls_from_html,
  get_images_from_html,
  extract_page_data
)

class TestCrawl(unittest.TestCase):
  def test_normalize_url_1(self):
    input_url = "https://blog.boot.dev/path"
    actual = normalize_url(input_url)
    expected = "blog.boot.dev/path"
    self.assertEqual(actual, expected)

  def test_normalize_url_2(self):
    input_url = "http://blog.boot.dev/path"
    actual = normalize_url(input_url)
    expected = "blog.boot.dev/path"
    self.assertEqual(actual, expected)

  def test_normalize_url_3(self):
    input_url = "https://blog.boot.dev/path/to/notwhere"
    actual = normalize_url(input_url)
    expected = "blog.boot.dev/path/to/notwhere"
    self.assertEqual(actual, expected)

  def test_normalize_url_4(self):
    input_url = "blog.boot.dev/path"
    actual = normalize_url(input_url)
    expected = "blog.boot.dev/path"
    self.assertEqual(actual, expected)

  def test_normalize_url_5(self):
    input_url = "blog.boot.dev"
    actual = normalize_url(input_url)
    expected = "blog.boot.dev"
    self.assertEqual(actual, expected)

  def test_normalize_url_6(self):
    input_url = "blog.boot"
    actual = normalize_url(input_url)
    expected = "blog.boot"
    self.assertEqual(actual, expected)

  def test_normalize_url_7(self):
    input_url = "blog.dev/path/to/nowhere"
    actual = normalize_url(input_url)
    expected = "blog.dev/path/to/nowhere"
    self.assertEqual(actual, expected)

  def test_get_h1_from_html_1(self):
    input_HTML = "<h1>hello</h1>"
    actual = get_h1_from_html(input_HTML)
    expected = "hello"
    self.assertEqual(actual, expected)

  def test_get_h1_from_html_2(self):
    input_HTML = "<title>random title</title><h1>bye</h1><p>random text</p>"
    actual = get_h1_from_html(input_HTML)
    expected = "bye"
    self.assertEqual(actual, expected)

  def test_get_h1_from_html_3(self):
    input_HTML = "<title>random title</title><p>random text</p>"
    actual = get_h1_from_html(input_HTML)
    expected = ""
    self.assertEqual(actual, expected)

  def test_get_first_paragraph_from_html_1(self):
    input_body = """<html><body>
        <p>Outside paragraph.</p>
        <main>
            <p>Main paragraph.</p>
        </main>
    </body></html>"""
    actual = get_first_paragraph_from_html(input_body)
    expected = "Main paragraph."
    self.assertEqual(actual, expected)

  def test_get_first_paragraph_from_html_2(self):
    input_body = """<html><body><p>Main paragraph.</p></body></html>"""
    actual = get_first_paragraph_from_html(input_body)
    expected = "Main paragraph."
    self.assertEqual(actual, expected)

  def test_get_first_paragraph_from_html_3(self):
    input_body = """<html><main><h1>hello</h1></main></html>"""
    actual = get_first_paragraph_from_html(input_body)
    expected = ""
    self.assertEqual(actual, expected)

  def test_get_first_paragraph_from_html_4(self):
      input_body = "<html><main></main><p>hello</p></html>"
      actual = get_first_paragraph_from_html(input_body)
      expected = "hello"
      self.assertEqual(actual, expected)

  def test_get_urls_from_html_1(self):
      input_url = "https://blog.boot.dev"
      input_body = '<html><body><a href="https://blog.boot.dev"><span>Boot.dev</span></a></body></html>'
      actual = get_urls_from_html(input_body, input_url)
      expected = ["https://blog.boot.dev"]
      self.assertEqual(actual, expected)

  def test_get_images_from_html_1(self):
    input_url = "https://blog.boot.dev"
    input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
    actual = get_images_from_html(input_body, input_url)
    expected = ["https://blog.boot.dev/logo.png"]
    self.assertEqual(actual, expected)

  def test_extract_page_data_basic(self):
    input_url = "https://blog.boot.dev"
    input_body = '''<html><body>
        <h1>Test Title</h1>
        <p>This is the first paragraph.</p>
        <a href="/link1">Link 1</a>
        <img src="/image1.jpg" alt="Image 1">
    </body></html>'''
    actual = extract_page_data(input_body, input_url)
    expected = {
        "url": "https://blog.boot.dev",
        "h1": "Test Title",
        "first_paragraph": "This is the first paragraph.",
        "outgoing_links": ["https://blog.boot.dev/link1"],
        "image_urls": ["https://blog.boot.dev/image1.jpg"]
    }
    self.assertEqual(actual, expected)
if __name__ == "__main__":
    unittest.main()