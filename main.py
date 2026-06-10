import os
import glob
import time
import sys
from agent import DramaAgent

def typewriter_print(text, delay=0.03, prefix=""):
    """Prints text character-by-character to create a live typing effect."""
    sys.stdout.write(prefix)
    sys.stdout.flush()
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def display_prologue():
    """Renders a cinematic background story crawl before the agents activate."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("🎬 " + "="*60 + " 🎬")
    print("        WELCOME TO 'THE COGNITIVE TRIANGLE' - EPISODE FINALE")
    print("🎬 " + "="*60 + " 🎬\n")
    
    backstory = [
        "PROLOGUE LOUNGE SYSTEM FEED...",
        "For the past six months, Julian and Leo have shared an office grid.",
        "Julian has been completely enamored with Evelyn, sending poems and logs.",
        "Leo, observing from the sidelines, stepped in three weeks ago with smooth talk.",
        "Evelyn has spent weeks texting both, dropping mixed signals to feed her validation.",
        "Tonight, Julian discovered a hidden encrypted message channel between Leo and Evelyn.",
        "He has forced this midnight meeting on the lounge terrace.",
        "Nobody leaves this room until Evelyn makes a final, exclusive commitment.",
        "INITIALIZING LOCAL WEIGHT ENGINES... THE DRAMA BEGINS NOW."
    ]
    
    for line in backstory:
        typewriter_print(line, delay=0.02, prefix=">> ")
        time.sleep(0.5)
    print("\n" + "—"*70 + "\n")
    time.sleep(1.5)

def check_conclusion(dialogue, inner_thought, current_speaker):
    """
    Evaluates the conversation to see if an end-state condition has been hit.
    Returns (True, message) if concluded, otherwise (False, None).
    """
    text_lower = dialogue.lower()
    thought_lower = inner_thought.lower()
    
    # Condition A: Evelyn makes a choice
    if current_speaker == "Evelyn":
        if "choose julian" in text_lower or "stay with julian" in text_lower or "be with julian" in text_lower:
            return True, "🏆 CONCLUSION REACHED: Evelyn has chosen Julian! Leo leaves the terrace in silence."
        if "choose leo" in text_lower or "stay with leo" in text_lower or "be with leo" in text_lower:
            return True, "🏆 CONCLUSION REACHED: Evelyn has chosen Leo! Julian's system experiences emotional core corruption."
            
    # Condition B: One of the guys gives up completely
    if "give up" in text_lower or "i'm leaving" in text_lower or "done with this" in text_lower:
        return True, f"💔 CONCLUSION REACHED: {current_speaker} has broken down, conceded defeat, and walked away from the lounge."
        
    return False, None

def run_simulation():
    # Discover and load profiles
    profile_path = os.path.join("profiles", "*.json")
    profile_files = glob.glob(profile_path)
    
    if not profile_files:
        print("❌ Error: No agent profiles found in the 'profiles/' directory!")
        return

    agents = []
    for file in profile_files:
        try:
            agent = DramaAgent.from_json(file)
            agents.append(agent)
        except Exception as e:
            print(f"⚠️ Failed to load profile {file}: {e}")

    agent_names = [a.name for a in agents]
    
    # Play background sequence
    display_prologue()
    
    initial_context = "The lounge is completely quiet. Evelyn is holding a drink, looking between Julian and Leo. Julian's hands are shaking. Leo is casually swirling his ice. Evelyn must make a choice."
    for agent in agents:
        agent.observe(initial_context)

    # 4. Infinite Loop Sequence Construction
    round_idx = 1
    simulating = True
    
    while simulating:
        print(f"⚡ [SIMULATION ROUND {round_idx}] ⚡")
        
        for current_agent in agents:
            round_info = f"Round {round_idx}. The tension is breaking. State your case or query the channels. Remember your secret agenda. We need a definitive conclusion on who Evelyn dates."
            
            # Loading cue
            sys.stdout.write(f"🧠 {current_agent.name} is computing their next move...")
            sys.stdout.flush()
            
            response_data = current_agent.formulate_turn(round_info, agent_names)
            
            # Wipe loading cue
            sys.stdout.write("\r" + " " * 60 + "\r")
            sys.stdout.flush()
            
            channel = response_data.get("channel", "PUBLIC").strip()
            thoughts = response_data.get("inner_monologue", "Calculating strategy.")
            dialogue = response_data.get("dialogue", "...")
            
            # Print the background thought processing track
            typewriter_print(thoughts, delay=0.01, prefix=f"🧠 [THOUGHT MATRIX] {current_agent.name}: ")
            
            # Process output channel delivery
            if channel == "PUBLIC" or channel not in agent_names:
                formatted_dialogue = f'"{dialogue}"'
                typewriter_print(formatted_dialogue, delay=0.03, prefix=f"📣 {current_agent.name} (Out Loud): ")
                for any_agent in agents:
                    any_agent.observe(f"{current_agent.name} said publicly: \"{dialogue}\"")
            else:
                formatted_dialogue = f'"{dialogue}"'
                typewriter_print(formatted_dialogue, delay=0.03, prefix=f"🤫 {current_agent.name} (Private text to {channel}): ")
                current_agent.observe(f"You secretly messaged {channel}: \"{dialogue}\"")
                target_node = next((a for a in agents if a.name == channel), None)
                if target_node:
                    target_node.observe(f"{current_agent.name} secretly texted you: \"{dialogue}\"")
            
            # Check if this statement triggers an end-state condition
            concluded, conclusion_message = check_conclusion(dialogue, thoughts, current_agent.name)
            if concluded:
                print("\n" + "🌟"*25)
                typewriter_print(conclusion_message, delay=0.04)
                print("🌟"*25)
                simulating = False
                break
                
            print() # Visual line break spacing
            time.sleep(0.8)
            
        round_idx += 1

if __name__ == "__main__":
    run_simulation()