# pytorch_mnist.py
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

# 1. Hyperparameters
BATCH_SIZE = 64
EPOCHS = 3
LEARNING_RATE = 0.001

# 2. Data loading & transforms
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,)) # Mean and std of MNIST dataset
])

train_dataset = datasets.MNIST(root='./data', train=True, download=True, transform=transform)
test_dataset = datasets.MNIST(root='./data', train=False, download=True, transform=transform)

train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE, shuffle=False)

# 3. Model Definition
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        # TODO: Define layers
        # Hint: 
        # Layer 1: Conv2d (1 in_channel -> 16 out_channels, kernel_size=3, padding=1)
        self.conv1 = nn.Conv2d(in_channels=1, out_channels=16, kernel_size= 3, padding= 1)
        # Layer 2: MaxPool2d (kernel_size=2)
        self.pool1 = nn.MaxPool2d(kernel_size= 2)
        # Layer 3: Conv2d (16 in_channels -> 32 out_channels, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(in_channels=16, out_channels=32, kernel_size=3, padding=1)
        # Layer 4: MaxPool2d (kernel_size=2)
        self.pool2 = nn.MaxPool2d(kernel_size=2)
        # (Think: MNIST input is 28x28. After one MaxPool (28/2 = 14), and another MaxPool (14/2 = 7).
        # So shape is batch_size x 32 channels x 7 x 7. Total features = 32 * 7 * 7)
        # Layer 5: Linear (32 * 7 * 7 -> 128)
        self.fc1 = nn.Linear(32 * 7 * 7, 128)
        # Layer 6: Linear (128 -> 10)
        self.fc2 = nn.Linear(128, 10)
        
    def forward(self, x):
        # TODO: Write the forward pass
        # Remember to apply an activation function (like torch.relu) after conv layers
        # Remember to flatten (x = x.view(x.size(0), -1)) before the linear layers!
        x = self.conv1(x)
        x = torch.relu(x)
        x = self.pool1(x)
        x = self.conv2(x)
        x = torch.relu(x)
        x = self.pool2(x)
        x = x.view(x.size(0), -1)
        x = self.fc1(x)
        x = self.fc2(x)

        return x

# Initialize model, loss, and optimizer
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = SimpleCNN().to(device)

# TODO: Define your criterion (loss function) and optimizer
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# 4. Training Loop
def train(model, loader, criterion, optimizer, device):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0
    
    for batch_idx, (inputs, labels) in enumerate(loader):
        inputs, labels = inputs.to(device), labels.to(device)
        
        # TODO: Implement the 5 training step pattern here
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        # Calculate training accuracy metrics
        _, predicted = outputs.max(1)
        total += labels.size(0)
        correct += predicted.eq(labels).sum().item()
        running_loss += loss.item()
        
    epoch_loss = running_loss / len(loader)
    epoch_acc = 100. * correct / total
    return epoch_loss, epoch_acc

# 5. Evaluation Loop
def evaluate(model, loader, criterion, device):
    model.eval()
    running_loss = 0.0
    correct = 0
    total = 0
    
    with torch.no_grad(): # Disable gradient computation during evaluation!
        for inputs, labels in loader:
            inputs, labels = inputs.to(device), labels.to(device)
            # TODO: Forward pass and calculate loss
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            # Calculate metrics
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()
            running_loss += loss.item()
            
    test_loss = running_loss / len(loader)
    test_acc = 100. * correct / total
    return test_loss, test_acc

# Run training
for epoch in range(1, EPOCHS + 1):
    train_loss, train_acc = train(model, train_loader, criterion, optimizer, device)
    test_loss, test_acc = evaluate(model, test_loader, criterion, device)
    print(f"Epoch {epoch}/{EPOCHS} | Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}% | Test Loss: {test_loss:.4f}, Test Acc: {test_acc:.2f}%")