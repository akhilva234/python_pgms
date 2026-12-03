class Time:
    __sec=0
    __min=0
    __hour=0
    def __init__(self,hr,mins,sec):
        self.__sec=sec
        self.__min=mins
        self.__hour=hr
    def __add__(self,other):
        total_seconds = self.__sec+other.__sec
        total_minutes = self.__min+other.__min
        total_hr = self.__hour+other.__hour

        if total_seconds>=60:
            total_minutes+=total_seconds//60
            total_seconds = total_seconds%60
        if total_minutes>=60:
            total_hr+=total_hr//60
            total_minutes = total_minutes%60

        return Time(total_hr,total_minutes,total_seconds)
    def display(self):
        print(f"{self.__hour:02d}:{self.__min:02d}:{self.__sec:02d}")

t1=Time(2,30,60)
t2=Time(4,30,60)
t3 = t1+t2
t3.display()


