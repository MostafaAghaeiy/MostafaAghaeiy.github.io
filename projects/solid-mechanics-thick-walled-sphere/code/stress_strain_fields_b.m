clc; clear; close all;

%% Parameters
E = 68.5e9;      % [Pa]
nu = 0.3;        % Poisson's ratio
Pi = 10e6;       % [Pa]

% Define cases as a struct array
cases(1).a = 0.5;
cases(1).b = 0.515;
cases(1).title = 't = 0.015 m';

cases(2).a = 0.5;
cases(2).b = 0.528;
cases(2).title = 't = 0.028 m ';

cases(3).a = 0.5;
cases(3).b = 0.541;
cases(3).title = 't = 0.041 m ';

cases(4).a = 0.5;
cases(4).b = 0.554;
cases(4).title = 't = 0.054 m';

cases(5).a = 0.5;
cases(5).b = 0.567;
cases(5).title = 't = 0.067 m ';

cases(6).a = 0.5;
cases(6).b = 0.58;
cases(6).title = 't = 0.08 m ';

theta = linspace(0, 2*pi, 300);

max_vm_all = zeros(1,length(cases)); % maximum von Mises stress of each case

% first compute the maximum von Mises stress of each case
for idx = 1:length(cases)
    a = cases(idx).a;
    b = cases(idx).b;
    r_vals = linspace(a, b, 300);

    sigma_r = (Pi * a^3 .* (r_vals.^3-b^3)) ./ (r_vals.^3 .* (b^3 - a^3));
    sigma_theta = (Pi * a^3 .* (2*r_vals.^3 + b^3)) ./ (2 * r_vals.^3 .* (b^3 - a^3));
    sigma_vm = sqrt(sigma_r.^2 - 2*sigma_r.*sigma_theta + sigma_theta.^2);

    max_vm_all(idx) = max(sigma_vm);
end

% common colour range based on the overall maximum stress
max_vm_global = max(max_vm_all);
caxis_range = [0 max_vm_global/1e6]; % [MPa]

% now plot the cases
for idx = 1:length(cases)
    a = cases(idx).a;
    b = cases(idx).b;
    r_vals = linspace(a, b, 300);

    sigma_r = (Pi * a^3 .* (r_vals.^3-b^3)) ./ (r_vals.^3 .* (b^3 - a^3));
    sigma_theta = (Pi * a^3 .* (2*r_vals.^3 + b^3)) ./ (2 * r_vals.^3 .* (b^3 - a^3));
    sigma_vm = sqrt(sigma_r.^2 - 2*sigma_r.*sigma_theta + sigma_theta.^2);

    % polar grid
    [RR, TT] = meshgrid(r_vals, theta);
    XX = RR .* cos(TT);
    YY = RR .* sin(TT);

    % repeat the von Mises stress over the angles (the stress depends on r only)
    ZZ = repmat(sigma_vm, length(theta), 1);

    % convert to MPa for the colour display
    ZZ_mpa = ZZ / 1e6;

    % draw the surface coloured by stress
    figure('Name', cases(idx).title);
    surf(XX, YY, zeros(size(ZZ)), ZZ_mpa, 'EdgeColor', 'none');
    axis equal tight;
    view(2);
    colormap jet;
    colorbar;
    caxis(caxis_range);  % same colour range for all cases
    title(['Von Mises Stress in ', cases(idx).title, ' Sphere (MPa)']);
    xlabel('X (m)');
    ylabel('Y (m)');
end
