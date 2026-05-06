# Ambulance Management System

A comprehensive web-based ambulance management interface built to match the provided Figma design specifications.

## Features

### 📱 Multi-Screen Interface
- **Registration Screen**: Ambulance and driver registration with form validation
- **OTP Verification**: Secure mobile number verification
- **Emergency Alert**: Critical alert display with countdown timer
- **Details View**: Comprehensive ambulance and hospital information
- **Success Confirmation**: Journey completion acknowledgment

### 🎨 Design Implementation
- **Exact Figma Match**: Pixel-perfect implementation of the provided design
- **Responsive Design**: Works seamlessly across desktop, tablet, and mobile devices
- **Inter Font Family**: Professional typography as specified
- **Color Scheme**: 
  - Primary Green: `#2F6B00` and `#15C544`
  - Alert Red: `#C30000`
  - Background Gradient: White to `#94E258`
  - Form Elements: `#E6E6E6`

### 🚀 Interactive Features
- **Form Validation**: Real-time input validation
- **State Management**: Smooth transitions between screens
- **Countdown Timer**: 5-second alert countdown
- **Keyboard Shortcuts**: Quick navigation for demo purposes
- **Sample Data**: Pre-filled forms for testing

## Files Structure

```
ambulance-management/
├── index.html                 # Main HTML file
├── ambulance-demo.css         # Stylesheet with Figma-matched styles
├── ambulance-demo.js          # JavaScript functionality
├── AmbulanceManagement.jsx    # React component version
├── AmbulanceManagement.css    # React component styles
└── README.md                  # This file
```

## Getting Started

### Option 1: HTML Demo (Recommended for Quick Testing)

1. Open `index.html` in a modern web browser
2. The interface will load with pre-filled sample data
3. Use the navigation buttons or keyboard shortcuts to explore

### Option 2: React Component

1. Import the React component in your project:
```jsx
import AmbulanceManagement from './AmbulanceManagement';
import './AmbulanceManagement.css';

function App() {
  return <AmbulanceManagement />;
}
```

## Usage Guide

### Registration Flow
1. **Fill Registration Form**:
   - Ambulance registration number
   - Driver name
   - Driver mobile number
   - Form validates in real-time

2. **Generate OTP**:
   - Click "Generate OTP" when form is complete
   - Simulates sending OTP to mobile number

3. **Verify OTP**:
   - Enter any 4+ digit code for demo purposes
   - Click "Verify" to proceed

4. **Alert Display**:
   - Emergency alert shows automatically
   - 5-second countdown to location view

5. **View Details**:
   - Displays ambulance and hospital information
   - Click X to close and proceed

6. **Success Screen**:
   - Confirms successful journey completion
   - Shows time taken (20 minutes)

## Demo Controls

### Navigation Buttons
Located at bottom-left corner:
- **Registration**: Return to initial form
- **OTP**: Jump to OTP verification
- **Alert**: Show emergency alert
- **Details**: Display information screen
- **Success**: Show completion screen
- **Reset**: Clear all data and restart

### Keyboard Shortcuts
- `Ctrl/Cmd + 1-5`: Navigate to screens 1-5
- `Ctrl/Cmd + R`: Reset demo

## Design Specifications

### Screen Dimensions
- **Form Containers**: 473px × 393px
- **Alert/Success Containers**: 503px × 557px
- **Details Container**: 1086px × 393px

### Typography
- **Font Family**: Inter (400, 600, 700 weights)
- **Title Text**: 24px, Weight 700
- **Form Text**: 24px, Weight 700
- **Alert Title**: 48px, Weight 700
- **Success Title**: 36px, Weight 700

### Border Radius
- **Containers**: 50px
- **Form Elements**: 20px
- **Buttons**: 20px
- **Close Button**: 100px (circular)

### Color Palette
```css
/* Primary Colors */
--primary-green: #2F6B00;
--success-green: #15C544;
--alert-red: #C30000;

/* Background Colors */
--gradient-start: #FFFFFF;
--gradient-end: #94E258;
--form-background: #E6E6E6;

/* Text Colors */
--primary-text: #000000;
--placeholder-text: #969696;
--button-text: #E8E8E8;
--light-text: #EBEBEB;
```

## Browser Compatibility

- ✅ Chrome (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ✅ Mobile browsers

## Responsive Breakpoints

- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: 320px - 767px

## Technical Features

### HTML Implementation
- Semantic HTML structure
- SVG icons (inline)
- Accessibility-friendly markup
- Meta viewport for mobile optimization

### CSS Implementation
- CSS Grid and Flexbox layouts
- Custom properties for theming
- Smooth transitions and hover effects
- Mobile-first responsive design

### JavaScript Implementation
- ES6+ modern JavaScript
- Class-based architecture
- Event delegation
- Local state management
- Keyboard event handling

## Future Enhancements

- [ ] Real OTP integration with SMS service
- [ ] GPS tracking integration
- [ ] Database connectivity for ambulance data
- [ ] Real-time location updates
- [ ] Push notifications
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Offline functionality

## License

This project is created for demonstration purposes based on the provided Figma design specifications.
