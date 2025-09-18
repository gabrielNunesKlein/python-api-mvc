from abc import ABC, abstractmethod

class PetDeleteerControllerInterface(ABC):

    @abstractmethod
    def delete(self, name: str) -> None:
        pass