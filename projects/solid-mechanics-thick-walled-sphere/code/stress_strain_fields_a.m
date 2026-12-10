clear all; close all; clc;

% Parameters
Pi = 1e6;         % Internal pressure [Pa]
a = 1;          % Inner radius [m]
b = 5;          % Outer radius [m]
E = 210e9;        % Young's modulus [Pa]
nu = 0.3;         % Poisson's ratio

% Radial grid
r = linspace(a, b, 1000);

% ---- u(r)
u = (Pi *(1 + nu) *a^3 / ( E * (b^3 - a^3))) .* (((1 - 2 * nu)/3) .* r + b^3 ./(2* r.^2));

% ---- Strains from u(r)
eps_r_u = diff(u) ./ diff(r);              % ε_r = du/dr
eps_r_u(end+1) = eps_r_u(end);             % Keep same length
eps_theta_u = u ./ r;                      % ε_θ = u(r)/r

% ---- Stresses
sigma_r = (Pi * a^3 ./ (b^3 - a^3)) .* (1 - (b^3 ./ r.^3));
sigma_theta = (Pi * a^3 ./ (b^3 - a^3)) .* (1 + (b^3 ./ (2 * r.^3)));

% ---- Strains using Hooke’s law
eps_r_Hooke = (1 / E) * (sigma_r - nu * sigma_theta);
eps_theta_Hooke = (1 / E) * (sigma_theta - nu * sigma_r);

% ---- Differences
diff_eps_r = eps_r_Hooke - eps_r_u;
diff_eps_theta = eps_theta_Hooke - eps_theta_u;

% ---- Plotting
figure;
subplot(3,1,1);
plot(r, eps_r_u, 'b', r, eps_r_Hooke, 'r--');
legend('ε_r from u(r)', 'ε_r from Hooke');
title('Radial Strain Comparison');
xlabel('r [m]'); ylabel('Strain');

subplot(3,1,2);
plot(r, eps_theta_u, 'b', r, eps_theta_Hooke, 'r--');
legend('ε_θ from u(r)', 'ε_θ from Hooke');
title('Hoop Strain Comparison');
xlabel('r [m]'); ylabel('Strain');

subplot(3,1,3);
plot(r, diff_eps_r, 'g', r, diff_eps_theta, 'm');
legend('Δε_r', 'Δε_θ');
title('Strain Differences (Hooke - u(r))');
xlabel('r [m]'); ylabel('Difference');

