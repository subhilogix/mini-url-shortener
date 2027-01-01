
function UrlHistory({ urls }) {
  if (urls.length === 0) {
    return (
      <section className="mx-auto mt-12 max-w-3xl px-6 pb-12">
        <h3 className="mb-5 text-xl font-bold text-slate-800">
          Recent Links
        </h3>

        <div className="rounded-2xl border border-gray-200 bg-white p-8 text-center shadow-sm">
          <p className="text-gray-500">
            No links shortened yet. Your recent links will appear here!
          </p>
        </div>
      </section>
    );
  }

  return (
    <section className="mx-auto mt-12 max-w-3xl px-6 pb-12">
      <div className="mb-5 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
        <h3 className="text-xl font-bold text-slate-800">
          Recent Links
        </h3>

        <span className="text-sm text-gray-500">
          {urls.length} shortened {urls.length === 1 ? "URL" : "URLs"}
        </span>
      </div>

      <div className="space-y-4">
        {urls.map((url) => (
          <div
            key={url.id}
            className="mt-2 inline-block break-all text-sm text-blue-600 hover:underline"
          >
            <p className="truncate font-medium text-slate-800">
              {url.original_url}
            </p>

            <a
              href={`http://127.0.0.1:8000/${url.short_code}`}
              target="_blank"
              rel="noopener noreferrer"
              className="mt-2 inline-block break-all text-sm text-blue-600 hover:underline"
            >
              http://127.0.0.1:8000/{url.short_code}
            </a>
          </div>
        ))}
      </div>
    </section>
  );
}

export default UrlHistory;
