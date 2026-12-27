# Joulethrift: the energy cost of deep learning

How much electricity does it take to teach a computer to recognise pictures, and how much accuracy do you lose by using less? Six image models were trained the same way on the same graphics card (Tesla T4) while [CodeCarbon](https://codecarbon.io) estimated the energy used.

![Accuracy against training energy for six models](results/accuracy-vs-energy.png)

| Model | Accuracy | Training energy | Saved against ViT-B/16 |
|---|---|---|---|
| MobileNetV3-Small | 90.0% | 4.4 Wh | 92% |
| EfficientNet-Lite0 | 88.4% | 8.0 Wh | 86% |
| MobileViT-S | 93.6% | 14.7 Wh | 75% |
| EfficientNet-B3 | 95.3% | 16.8 Wh | 71% |
| ResNet50 | 94.8% | 18.5 Wh | 68% |
| ViT-B/16 | 95.8% | 58.7 Wh | |

**EfficientNet-B3 is the best all-round choice:** it came within half a point of the largest model for less than a third of the energy. MobileNetV3-Small suits jobs where 90% is enough.

## What the other nine experiments can't tell you

`results/experiments.csv` also holds pruned, quantised and distilled models. Their accuracy is valid, but their energy figures miss part of the work, so don't compare them with the table above:

- **Pruned:** the first five training rounds were not counted. That alone explains the apparent saving of about half. Against full models that also trained for five rounds, pruning saved only 2% to 8%.
- **Quantised:** only the conversion was counted, about a second, and not the training before it.
- **Distilled:** training the larger "teacher" model was not counted.

## Limits

- Each model was trained once, on 5,000 CIFAR-10 pictures for 10 rounds, and tested on 1,000. Gaps of a point or two could be chance.
- The best score across the rounds was picked using the test pictures, so accuracy is slightly optimistic.
- Compare energy and not CO2: the runs took place in different countries, whose electricity differs.

## Run it

```bash
pip install -r requirements.txt
python analyse.py
```

This redraws the chart from the saved results. To train again, open the files in `notebooks/` in order on a machine with a graphics card. They were not rerun after the tidy-up.
