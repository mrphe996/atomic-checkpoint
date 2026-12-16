// Section addresses (/maths/, /pricing/ …) are copies of the home page that Google can list as their own results.
// Opened in a browser, they become the app at that section: the path goes back to / (so the app's relative files load)
// and the section's hash route is added. Runs first in <head>, before any relative file is requested.
(function () { var m = document.querySelector('meta[name="camday-route"]'); if (m) history.replaceState(null, '', '/' + (location.hash || '#' + m.content)); })();
