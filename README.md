Responsive Web Design (HTML + CSS)

This project is a practical example of responsive web design using only HTML and CSS, feel free to use. No dependencies or terminal usage required: just copy the files and open them in your browser.

## Demonstrated Capabilities
- **Accessible web pages**: Use of semantic tags and best practices to improve accessibility.
- **Semantic HTML layout**: Clear and logical structure using `<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`, etc.
- **Responsive design**: Media queries, flexbox, and grid to ensure the page looks great on any device (mobile, tablet, desktop).

## How to use this project?
1. Download or clone the repository.
2. Open the `index.html` file in your browser.
3. Modify the HTML and CSS as needed.

## Recommended structure
- `index.html`: Main structure of the page.
- `styles.css`: Custom styles and responsive rules.

## Customization
You can easily adapt colors, fonts, and layout by editing the `estilos.css` file.

---

Perfect for learning and practicing modern web design without complications!

## Security model and decisions

This is a static responsive-design demonstration. It has no server-side data
processing or third-party JavaScript. External images and embeds are limited
by a meta CSP to the Imgur, YouTube, and Google Docs origins used by the page;
all other scripts and styles must be same-origin. Links opened in a new tab
carry `rel="noopener noreferrer"`.

The page retains its remote images and iframe content rather than copying
third-party media into this repository. These providers can observe visits and
their embedded content is outside this project's control. Dynamic background
elements are created with DOM methods; CSS is kept in the stylesheet instead
of being injected from JavaScript. Smooth scrolling respects reduced-motion
preferences.

## Verification

Open `index.html` in a browser and run the static security regression check:

```bash
python -m unittest discover -s tests -v
```

The three security tests inspect HTML markup and security attributes only.
They do not test visual rendering, interaction, keyboard behavior, or CSP
enforcement in a browser.
