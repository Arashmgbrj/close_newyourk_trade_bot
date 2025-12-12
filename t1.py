import MetaTrader5 as mt5

class Connection:
    def __init__(self, login, password, server):
        self.Login = login
        self.password = password
        self.server = server
    
    def connect_server(self):
        if not mt5.initialize():
            print("Initialization failed")
            mt5.shutdown()
            return
        if mt5.login(self.Login, password=self.password, server=self.server):
            print("Logged in successfully")
        else:
            print("Login failed")
            mt5.shutdown()
class Data_fetchin extend Connection
my_bot = Bot(login=186329, password="Alpha13821382@", server="AronMarkets-Demo")
my_bot.connect_server()