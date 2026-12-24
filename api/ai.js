export default async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ error: "Method not allowed" });
  }
  const apiKey = process.env.OPENROUTER_API_KEY;
  if (!apiKey) return res.status(503).json({ error: "Study AI пока не настроен" });
  const message = (req.body || {}).message;
  if (typeof message !== "string" || !message.trim()) return res.status(400).json({ error: "Введите условие задания" });
  if (message.length > 12000) return res.status(413).json({ error: "Сообщение слишком длинное" });
  try {
    const response = await fetch("https://openrouter.ai/api/v1/chat/completions", {
      method: "POST",
      headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "openai/gpt-4o-mini",
        messages: [
          { role: "system", content: "Ты Study AI — учебный помощник. Объясняй школьные задания по шагам на русском языке. Помогай понять ход решения, проверяй попытки ученика и не выдавай себя за учителя." },
          { role: "user", content: message.trim() }
        ]
      })
    });
    const result = await response.json().catch(() => null);
    if (!response.ok) return res.status(502).json({ error: "Не удалось получить ответ ИИ" });
    const answer = result?.choices?.[0]?.message?.content;
    if (typeof answer !== "string" || !answer.trim()) return res.status(502).json({ error: "ИИ не вернул ответ" });
    return res.status(200).json({ answer: answer.trim() });
  } catch {
    return res.status(500).json({ error: "Ошибка сервера" });
  }
}
