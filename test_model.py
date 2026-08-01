from transformers import pipeline

model = 'suno/bark-small'
print('model', model)

try:
    tts = pipeline('text-to-audio', model=model)
    print('pipeline created:', tts)
    output = tts('سلام')
    print('output type', type(output))
    print('output repr', repr(output)[:500])
    if isinstance(output, dict):
        print('keys', list(output.keys()))
    if isinstance(output, list):
        print('len', len(output))
        if output:
            print('first keys', list(output[0].keys()))
except Exception as exc:
    import traceback
    traceback.print_exc()
