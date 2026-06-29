import webbrowser


class BrowserTool:

    @staticmethod
    def open_youtube():

        webbrowser.open("https://youtube.com")

        return "Đã mở YouTube."

    @staticmethod
    def open_google():

        webbrowser.open("https://google.com")

        return "Đã mở Google."

    @staticmethod
    def search_google(query):

        url = f"https://www.google.com/search?q={query}"

        webbrowser.open(url)

        return f"Đang tìm kiếm {query}"