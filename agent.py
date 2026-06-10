import json
import ollama

class DramaAgent:
    def __init__(self, name, model_name, personality, secret_agenda, base_temp=0.7):
        self.name = name
        self.model_name = model_name
        self.personality = personality
        self.secret_agenda = secret_agenda
        self.memory = []
        self.current_temp = base_temp

    @classmethod
    def from_json(cls, filepath):
        """Plugin Loader: Instantiates an agent dynamically from a config file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return cls(
            name=data['name'],
            model_name=data['model_name'],
            personality=data['personality'],
            secret_agenda=data['secret_agenda'],
            base_temp=data.get('base_temp', 0.7)
        )

    def observe(self, log_entry):
        self.memory.append(log_entry)

    def formulate_turn(self, round_info, agent_names):
        json_schema = {
            "type": "object",
            "properties": {
                "channel": {"type": "string", "description": "Must be exactly 'PUBLIC' or the exact name of a character."},
                "inner_monologue": {"type": "string", "description": "Your raw strategic tracking thoughts."},
                "dialogue": {"type": "string", "description": "Your spoken words or private text."}
            },
            "required": ["channel", "inner_monologue", "dialogue"]
        }

        system_prompt = f"""
            You are {self.name}. You are stuck in a high-stakes psychological love triangle finale.
            YOUR PERSONALITY: {self.personality}
            YOUR SECRET AGENDA: {self.secret_agenda}
            OTHER CHARACTERS IN THE ROOM: {', '.join([name for name in agent_names if name != self.name])}

            CRITICAL EXECUTION POLICIES:
            1. Adopt a highly distinct linguistic cadence unique to your profile. Never sound like an AI assistant.
            2. The conversation MUST reach a conclusion on who Evelyn dates exclusively. Do not stall. Force a final decision or break under the pressure.
            3. If you are Evelyn, you must eventually choose either Julian or Leo definitively using the exact phrasing 'I choose Julian' or 'I choose Leo' once the narrative tension peaks.
            4. If you are Julian or Leo and the gaslighting/jealousy becomes completely unbearable, you may declare defeat and leave.
            """

        recent_history = "\n".join(self.memory[-10:])
        prompt_content = f"{round_info}\n\nHISTORY:\n{recent_history}\n\nGenerate your response:"

        try:
            response = ollama.generate(
                model=self.model_name,
                system=system_prompt,
                prompt=prompt_content,
                format=json_schema,
                options={"temperature": self.current_temp, "presence_penalty": 1.4}
            )
            return json.loads(response['response'].strip())
        except Exception as e:
            return {"channel": "PUBLIC", "inner_monologue": f"Error: {str(e)}", "dialogue": "..."}