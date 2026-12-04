from abc import ABC, abstractmethod

class BaseAIProvider(ABC):

    @abstractmethod
    def generate(
        self,
        system_prompt : str,
        user_prompt : str,
    ) -> str:
        """
        Generate a response using the configured AI model.

        Args:
            system_prompt: Instructions defining the AI's role and behaviour.
            user_prompt: The actual task or question.

        Returns:
            The model's generated response as a string.
        """
        pass