import { useState } from "react";
function ResultCard({ data }) {
  const shortUrl = `http://127.0.0.1:8000/${data.short_code}`;

    const [copied, setCopied] = useState(false);

    async function handleCopy() {
        try {
        await navigator.clipboard.writeText(shortUrl);
        setCopied(true);

        setTimeout(() => {
        setCopied(false);
        }, 2000);
    } catch {
    alert("Unable to copy URL.");
  }
}

  
  return (
    <section className="mx-auto mt-8 max-w-3xl px-6">
      <div className="rounded-2xl border border-green-200 bg-green-50 p-6 shadow-sm">
        <p className="mb-3 text-sm font-medium text-green-700">
          Your shortened URL is ready!
        </p>

        <div className="flex flex-col items-start gap-4 sm:flex-row sm:items-center sm:justify-between">
          <a
            href={shortUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="break-all font-semibold text-blue-600 hover:underline"
          >
            {shortUrl}
          </a>

          <button
            onClick={handleCopy}
            className="w-full shrink-0 rounded-lg bg-green-600 px-5 py-2.5 font-semibold text-white transition hover:bg-green-700 sm:w-auto"
          >
            {copied ? "Copied!" : "Copy"}
          </button>
        </div>
      </div>
    </section>
  );
}

export default ResultCard;