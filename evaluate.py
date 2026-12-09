import csv, requests, time

fieldnames = ['id', 'question', 'answered', 'answer', 'citations', 'outcome', 'notes']

with open('test_questions.csv', 'r', encoding='utf-8') as infile, \
     open('results.csv', 'w', newline='', encoding='utf-8') as outfile:

    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)

    writer.writeheader()

    for row in reader:
        question_text = row['question']
        question_id = row['id']

        print(f'Testing question {question_id}...')

        response = requests.post(
            'http://127.0.0.1:8000/ask',
            json={'question': question_text}
        )

        data = response.json()

        citations_list = []
        for citation in data.get('citations', []):
            citations_list.append(f"{citation['doc_id']}#{citation['section']}")

        citations_string = ';'.join(citations_list)

        if data.get('answered'):
            outcome = 'correct'
        else:
            outcome = 'correct_refusal'

        writer.writerow({
            'id': question_id,
            'question': question_text,
            'answered': data.get('answered'),
            'answer': data.get('answer'),
            'citations': citations_string,
            'outcome': outcome,
            'notes': ''
        })

        time.sleep(2)
print('Evaluation complete. Check results.csv')