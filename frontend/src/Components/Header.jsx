
function Header() {
  return (
    <header className="flex flex-col items-center justify-between gap-2 px-5 py-5 sm:flex-row sm:px-8">
      <h1 className="text-3xl font-bold text-blue-600">
        mini<span className="text-green-500">.</span>
      </h1>

      <p className="text-sm text-gray-500">
        Make your URLs mini.
      </p>
    </header>
  );
}

export default Header;
