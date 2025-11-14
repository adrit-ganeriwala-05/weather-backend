class Weather:
    def __init__(self,cityName,temperature):
        self.cityName=cityName
        self.temperature=temperature
    
    def show(self):
        print(f"The temperature in the {self.cityName} is {self.temperature} ")