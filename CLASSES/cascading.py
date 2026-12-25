import joblib
import numpy as np

model1 = joblib.load('model1.pkl')
model2 = joblib.load('model2.pkl')
model3 = joblib.load('model3.pkl')


def casc(keyword):
    result = []

    for sample in keyword:
        prob1 = model1.predict_proba([sample])

        if np.max(prob1) >= 0.9:
            pred = model1.predict([sample])[0]

        else:
            prob2 = model2.predict_proba([sample])

            if np.max(prob2) > 0.85:
                pred = model2.predict([sample])[0]

            else:
                pred = model3.predict([sample])[0]

        result.append(pred)

    return result