from abc import ABC, abstractmethod
from instructor import OpenAISchema


# Define the BasePlugin abstract class
class BasePlugin(ABC, OpenAISchema):
    @abstractmethod
    def run(self):
        pass
