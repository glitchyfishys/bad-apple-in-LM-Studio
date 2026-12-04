import os

if __name__ == "__main__":
    string = ""
    i = 1

    while os.path.exists(f"out{i:04d}.jpg.txt"):
      text = ""
      with open(f"out{i:04d}.jpg.txt", 'r') as f:
        for line in f:
          text += line
    
      text = text.replace("\n", "\\n").replace(" ", "⠀")
      string += f'''
      {{
        "versions": [
          {{
            "type": "multiStep",
            "role": "assistant",
            "senderInfo": {{
              "senderName": "Frame {i}"
            }},
            "steps": [
              {{
                "type": "contentBlock",
                "stepIdentifier": "0",
                "content": [
                  {{
                    "type": "text",
                    "text": "{text}"
                  }}
                ],
                "genInfo": {{
                  "indexedModelIdentifier": "Bad Apple!!",
                  "identifier": "Bad Apple!!"
                }},
                "defaultShouldIncludeInContext": true,
                "shouldIncludeInContext": true
              }}
            ]
          }}
        ],
        "currentlySelected": 0
      }}{ os.path.exists(f"out{(i + 1):04d}.jpg.txt") and "," or ""}'''
      print(f"frame {i} done")
      i += 1
    
    with open("0.conversation.json", 'w') as f:
            f.write(
f'''{{
  "name": "Bad Apple In LM Studio",
  "pinned": false,
  "createdAt": 0,
  "preset": "@local:null",
  "tokenCount": {i - 1},
  "userLastMessagedAt": 0,
  "assistantLastMessagedAt": 0,
  "systemPrompt": "",
  "messages": [
''' + string +
'''
  ],
  "perChatPredictionConfig": {
    "fields": []
  },
  "lastUsedModel": {
    "identifier": "Bad Apple!!",
    "indexedModelIdentifier": "Bad Apple!!",
    "instanceLoadTimeConfig": {
      "fields": []
    },
    "instanceOperationTimeConfig": {
      "fields": []
    }
  }
}''' )
    
    
    print("Oh we're done here!")

