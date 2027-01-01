import { useState } from "react";
import { shortenUrl } from "../services/api";

function UrlForm({ onUrlShortened }) {
  const [originalUrl, setOriginalUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
function isValidUrl(value) {
  try {
    const url = new URL(value);

    return (
      url.protocol === "http:" ||
      url.protocol === "https:"
    );
  } catch {
    return false;
  }
}
  async function handleSubmit(event) {
    
    event.preventDefault();
    if (!isValidUrl(originalUrl)) {
  setError("Please enter a valid HTTP or HTTPS URL.");
  return;
}
    setLoading(true);
    setError("");

    try {
      const data = await shortenUrl(originalUrl);
      onUrlShortened(data);
      setOriginalUrl("");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="mx-auto mt-16 max-w-3xl px-6 text-center">
      <h2 className="text-4xl font-bold text-slate-800">
        Shorten your links.
        <span className="text-blue-600"> Simplify your world.</span>
      </h2>

      <p className="mt-4 text-gray-500">
        Transform long URLs into short, shareable links in seconds.
      </p>

      <form
        onSubmit={handleSubmit}
        className="mt-10 flex flex-col gap-3 rounded-2xl bg-white p-3 shadow-lg sm:flex-row"
      >
        <input
          type="url"
          required
          value={originalUrl}
          onChange={(event) => setOriginalUrl(event.target.value)}
          placeholder="Paste your long URL here..."
          className="w-full min-w-0 flex-1 rounded-xl border border-gray-200 px-4 py-3 outline-none focus:border-blue-500"
        />

        <button
          type="submit"
          disabled={loading}
          className="w-full shrink-0 rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-60 sm:w-auto"
        >
          {loading ? "Shortening..." : "Shorten URL"}
        </button>
      </form>

      {error && (
        <p className="mt-4 text-sm text-red-500">
          {error}
        </p>
      )}
    </section>
  );
}

export default UrlForm;