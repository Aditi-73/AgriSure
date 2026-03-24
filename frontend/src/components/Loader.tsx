export const Loader = ({ label = 'Loading...' }: { label?: string }) => (
  <div className="card p-6 text-center animate-rise">
    <div className="mx-auto mb-3 h-10 w-10 animate-spin rounded-full border-4 border-field/30 border-t-field" />
    <p className="text-sm text-slate-700">{label}</p>
  </div>
);
