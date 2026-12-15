import abc

class DataProcessor (ABC)
    @abstractmethod
    def validate(self, data: Any) -> bool: # validate data for current processor

    @abstractmethod
    def ingest(self, data: Any) -> None: # process input data
        if not validate(self, data: Any)
            raise ValueError:
                print("The data is not valid.")

    def output(self) -> tuple[int, str]: # output ingested data

class NumericProcessor (DataProcessor)
    ingest()

class TextProcessor (DataProcessor)
    pass

class LogProcessor (DataProcessor)
    pass


class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def bar(self):
        print("hello")
    def baz(self) -> str:
        return ("world")
    @property
    def baaz(self) -> str:
        return ("world")
    @property
    def name(self) -> str:
        return (f"{self.__type}, {self.__name}")
    

foo = Point(1,2)
foo.x
print(plant.name)
foo.bar()
foo.baz()
foo.baaz
