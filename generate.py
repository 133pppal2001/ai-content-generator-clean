from transformers import GPT2LMHeadModel, GPT2Tokenizer

def main():
    model_name = 'distilgpt2'

    tokenizer = GPT2Tokenizer.from_pretrained(model_name)
    model = GPT2LMHeadModel.from_pretrained(model_name)

    prompt = input("Enter a prompt: ")
    inputs = tokenizer(prompt, return_tensors="pt")

    outputs = model.generate(inputs.input_ids, max_length=150, do_sample=True, top_k=50, temperature=0.7)
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)

    print("\nGenerated Text:\n")
    print(text)

if __name__ == "__main__":
    main()
