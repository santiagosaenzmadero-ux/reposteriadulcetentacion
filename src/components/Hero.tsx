export default function Hero() {
  return (
    <section
      id="inicio"
      className="bg-pink-100 px-6 py-24"
    >
      <div className="mx-auto max-w-7xl text-center">
        <p className="mb-4 text-lg font-medium text-pink-700">
          Repostería artesanal
        </p>

        <h2 className="text-5xl font-bold text-pink-950 md:text-6xl">
          Endulzá tus momentos
        </h2>

        <p className="mx-auto mt-6 max-w-2xl text-lg text-gray-700">
          Tortas, cupcakes, cookies y postres preparados
          artesanalmente para hacer tus momentos aún más especiales.
        </p>

        <div className="mt-8 flex justify-center gap-4">
          <a
            href="#productos"
            className="rounded-full bg-pink-600 px-7 py-3 font-semibold text-white hover:bg-pink-700"
          >
            Ver productos
          </a>

          <a
            href="#contacto"
            className="rounded-full border border-pink-600 px-7 py-3 font-semibold text-pink-700 hover:bg-pink-200"
          >
            Contactanos
          </a>
        </div>
      </div>
    </section>
  );
}