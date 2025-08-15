# vue-petshop

```sh
npm create vue@latest // Создаем проект в папке с проектами
npm create vite@latest my-project
git init && git add -A && git commit -m "initial commit" // Инициализируем репозиторий
```

Добавляем в проект необходимые пакеты:

- Vue Language Features;
- Vetur;

Устанавливаем зависимости
Для tailwindcss читаем здесь: <https://tailwindcss.com/docs/installation/using-vite>

```sh
npm install tailwindcss @tailwindcss/vite (npm install -D tailwindcss @tailwindcss/vite)

npx clear-npx-cache
npm audit fix --force
```

Для отладки проектов на Vue необходимо установить расширение

```sh
vue.js devtools
```

Для формирования структуры файла используем snippet и жмём tab

```sh
vbase
```

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Compile and Minify for Production

```sh
npm run build
```

### Lint with [ESLint](https://eslint.org/)

```sh
npm run lint
```
