import { loadUnits } from './loader.js';
export { openSealed } from './loader.js';
export const UNITS = await loadUnits(`${Deno.env.get('SUPABASE_URL')}/storage/v1/object/sealed/units.enc`);
