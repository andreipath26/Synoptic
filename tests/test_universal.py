import json

from app.services.universal import fetch_universal


class Response:
    def __init__(self, content, content_type):
        self.content = content.encode()
        self.text = content
        self.headers = {"content-type": content_type}
        self.url = "https://example.test/source"

    def raise_for_status(self):
        return None

    def json(self):
        return json.loads(self.text)


def test_universal_ingestion_supports_json_csv_xml_cap_and_sitemap(monkeypatch):
    cases = [
        ("json", '{"results":[{"title":"JSON record","url":"https://example.test/1"}]}', "application/json"),
        ("csv", "title,url\nCSV record,https://example.test/2\n", "text/csv"),
        ("xml", "<records><record><title>XML record</title><link>/3</link></record></records>", "application/xml"),
        ("cap", "<alert><info><event>Flood warning</event><description>Take care</description><sent>2027-01-01T00:00:00Z</sent></info></alert>", "application/cap+xml"),
        ("sitemap", "<urlset><url><loc>https://example.test/4</loc></url></urlset>", "application/xml"),
    ]
    for kind, body, content_type in cases:
        monkeypatch.setattr("app.services.universal.httpx.get", lambda *args, _body=body, _type=content_type, **kwargs: Response(_body, _type))
        items, _ = fetch_universal("https://example.test/source", kind)
        assert items

