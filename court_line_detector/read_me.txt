You are using ResNet50 architecture

pretrained=False means:

❌ NOT using ImageNet weights

✅ You will load your own trained weights
🔹 What is self.model.fc?

fc = fully connected layer

It is the LAST layer of ResNet50

Original ResNet50:

fc: Linear(2048 → 1000)


(1000 ImageNet classes)

What is self.model.fc.in_features?

Number of input features to the FC layer

For ResNet50:

2048

🔹 Why 14 * 2?

You are predicting keypoints

Each keypoint = (x, y)

Total keypoints = 14

14 × 2 = 28 outputs


So this line means:

Replace the last fully connected layer to output 28 values


🟢 Step 1: Object is created in memory
detector = CourtLineDetector("court_model.pth")


Python allocates memory for detector

Calls __init__

🟢 Step 2: ResNet50 architecture is created
self.model = models.resnet50(pretrained=False)


What this does:

Creates the full ResNet50 architecture

All layers exist (Conv, BN, FC, etc.)

❌ Weights are randomly initialized

❌ No training

❌ No file access

Think of this as:

“Create an empty ResNet50 skeleton with random numbers”

🟢 Step 3: Replace the LAST layer
self.model.fc = torch.nn.Linear(self.model.fc.in_features, 28)


What happens:

The original FC layer (2048 → 1000) is deleted

A new FC layer (2048 → 28) is attached

Weights of this new FC layer are random

At this moment:

Model is untrained

Output size = 28

🟢 Step 4: Load trained weights from disk
self.model.load_state_dict(
    torch.load(model_path, map_location='cpu')
)


This is the MOST IMPORTANT STEP.

What happens internally:

torch.load(model_path)

Reads a .pth file from disk

File contains numbers only (weights & biases)

load_state_dict(...)

Matches each weight in the file

Assigns it to the corresponding layer in self.model

Overwrites the random weights

Now:

Convolution layers → trained weights

FC layer → trained weights

Model is ready for inference

What happens when __init__ is called?
self.transform = transforms.Compose([...])


No image is processed yet ❌

No computation happens ❌

You are just storing instructions

Think of it as a recipe, not cooking yet

When do transforms actually run?

Transforms run when you later do something like:

input_tensor = self.transform(image)


Now let’s see exactly what happens step by step.


Raw image (OpenCV)
 ↓
Convert to PIL
 ↓
Resize to 224×224
 ↓
Convert to float tensor (0–1)
 ↓
Normalize (ImageNet stats)
 ↓
Ready for ResNet
