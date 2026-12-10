% Cam Profile Analysis
clear all , close all ,clc;

% Parameters
L = 2.2; % Max lift (cm)
omega = (2 * pi * 3200) / 60; % Angular velocity (rad/s)
beta_rise = 2*pi/3; % Rise angle (rad)
beta_return = 2*pi/3; % Return angle (rad)

% Theta array (0 to 360 degrees, used for plotting and the dwell/rise/return intervals)
theta = linspace(0, 360, 361);

% Initialize arrays for displacement, velocity, and acceleration
s_uniform = zeros(size(theta));
v_uniform = zeros(size(theta));
a_uniform = zeros(size(theta));

s_parabolic = zeros(size(theta));
v_parabolic = zeros(size(theta));
a_parabolic = zeros(size(theta));

s_harmonic = zeros(size(theta));
v_harmonic = zeros(size(theta));
a_harmonic = zeros(size(theta));
x_u=zeros(size(theta));
y_u=zeros(size(theta));
x_p=zeros(size(theta));
y_p=zeros(size(theta));
x_h=zeros(size(theta));
y_h=zeros(size(theta));
% Calculations for each motion type
for i = 1:length(theta)
    t = theta(i);
    
    % 1. Uniform Motion (4 phases)
    if t <= 60 % 1st Dwell
        s_uniform(i) = 0;
        v_uniform(i) = 0;
        a_uniform(i) = 0;
    elseif t <= 180 % Rise (60 to 180)
        x = deg2rad(t - 60); % phase angle (rad)
        s_uniform(i) = (L / beta_rise) * x;
        v_uniform(i) = (L / beta_rise) * omega;
        a_uniform(i) = 0;
    elseif t <= 240 % 2nd Dwell
        s_uniform(i) = L;
        v_uniform(i) = 0;
        a_uniform(i) = 0;
    else % Return (240 to 360)
        x = deg2rad(t - 240); % phase angle (rad)
        s_uniform(i) = L - (L / beta_return) * x;
        v_uniform(i) = -(L / beta_return) * omega;
        a_uniform(i) = 0;
    end
    
    % 2. Parabolic Motion (6 phases)
    if t <= 60 % 1st Dwell
        s_parabolic(i) = 0;
        v_parabolic(i) = 0;
        a_parabolic(i) = 0;
    elseif t <= 120 % Rise Part 1 (60 to 120)
        x = deg2rad(t - 60); % phase angle (rad)
        s_parabolic(i) = (2 * L / beta_rise^2) * x^2;
        v_parabolic(i) = (4 * L / beta_rise^2) * x * omega;
        a_parabolic(i) = (4 * L / beta_rise^2) * omega^2;
    elseif  t <= 180 % Rise Part 2 (120 to 180)
        x = deg2rad(t - 60); % phase angle (rad)
        s_parabolic(i) = -(2 * L / beta_rise^2) * x^2 + (4 * L / beta_rise) * x - L;
        v_parabolic(i) = (-(4 * L / beta_rise^2) * x + (4 * L / beta_rise)) * omega;
        a_parabolic(i) = -(4 * L / beta_rise^2) * omega^2;
    elseif t <= 240 % 2nd Dwell
        s_parabolic(i) = L;
        v_parabolic(i) = 0;
        a_parabolic(i) = 0;
    elseif t <= 300 % Return Part 1 (240 to 300)
        x = deg2rad(t - 240); % phase angle (rad)
        s_parabolic(i) = -(2 * L / beta_return^2) * x^2 + L;
        v_parabolic(i) = -(4 * L / beta_return^2) * x * omega;
        a_parabolic(i) = -(4 * L / beta_return^2) * omega^2;
    else % Return Part 2 (300 to 360)
        x = deg2rad(t - 240); % phase angle (rad)
        s_parabolic(i) = (2 * L / beta_return^2) * x^2 - (4 * L / beta_return) * x+2*L;
        v_parabolic(i) = ((4 * L / beta_return^2) * x - (4 * L / beta_return)) * omega;
        a_parabolic(i) = (4 * L / beta_return^2) * omega^2;
    end
    
    % 3. Harmonic Motion (4 phases)
    if t <= 60 % 1st Dwell
        s_harmonic(i) = 0;
        v_harmonic(i) = 0;
        a_harmonic(i) = 0;
    elseif t <= 180 % Rise (60 to 180)
        x = deg2rad(t - 60); % phase angle (rad)
        s_harmonic(i) = (L / 2) * (1 - cos(pi * x / beta_rise));
        v_harmonic(i) = (L * pi / (2 * beta_rise)) * sin(pi * x / beta_rise) * omega;
        a_harmonic(i) = (L * pi^2 / (2 * beta_rise^2)) * cos(pi * x / beta_rise) * omega^2;
    elseif t <= 240 % 2nd Dwell
        s_harmonic(i) = L;
        v_harmonic(i) = 0;
        a_harmonic(i) = 0;
    else % Return (240 to 360)
        x = deg2rad(t - 240); % phase angle (rad)
        s_harmonic(i) = (L / 2) * (1 + cos(pi * x / beta_return));
        v_harmonic(i) = -(L * pi / (2 * beta_return)) * sin(pi * x / beta_return) * omega;
        a_harmonic(i) = -(L * pi^2 / (2 * beta_return^2)) * cos(pi * x / beta_return) * omega^2;
      
  

    end
      r_u=2.5+s_uniform(i);
      x_u(i)=r_u*cosd(t-60);
      y_u(i)=r_u*sind(t-60);

      r_p=2.5+s_parabolic(i);
      x_p(i)=r_p*cosd(t-60);
      y_p(i)=r_p*sind(t-60);

      r_h=2.5+s_harmonic(i);
      x_h(i)=r_h*cosd(t-60);
      y_h(i)=r_h*sind(t-60); 
end

% Plotting
figure;

% Displacement
plot(theta, s_uniform, 'b', 'DisplayName', 'Uniform', 'LineWidth',2);
hold on;
plot(theta, s_parabolic, 'r', 'DisplayName', 'Parabolic', 'LineWidth',2);
plot(theta, s_harmonic, 'g', 'DisplayName', 'Harmonic', 'LineWidth',2);
title('Displacement vs. Angle');
xlabel('Theta (degrees)');
ylabel('Displacement (cm)');
legend;
grid on;

% Velocity
figure;
plot(theta, v_uniform, 'b', 'DisplayName', 'Uniform', 'LineWidth',2);
hold on;
plot(theta, v_parabolic, 'r', 'DisplayName', 'Parabolic', 'LineWidth',2);
plot(theta, v_harmonic, 'g', 'DisplayName', 'Harmonic', 'LineWidth',2);
title('Velocity vs. Angle');
xlabel('Theta (degrees)');
ylabel('Velocity (cm/s)');
legend;
grid on;

% Acceleration
figure;
plot(theta, a_uniform, 'b', 'DisplayName', 'Uniform', 'LineWidth',2);
hold on;
plot(theta, a_parabolic, 'r', 'DisplayName', 'Parabolic', 'LineWidth',2);
plot(theta, a_harmonic, 'g', 'DisplayName', 'Harmonic', 'LineWidth',2);
title('Acceleration vs. Angle');
xlabel('Theta (degrees)');
ylabel('Acceleration (cm/s^2)');
legend;
grid on;
figure
plot(x_u, y_u, 'b', 'LineWidth', 2, 'DisplayName', 'uniform');
title('uniform Cam Profile');
xlabel('X (cm)');
ylabel('Y (cm)');
legend;
grid on;
axis equal;
figure
plot(x_p, y_p, 'r', 'LineWidth', 2, 'DisplayName', 'parabolic');
title('parabolic Cam Profile');
xlabel('X (cm)');
ylabel('Y (cm)');
legend;
grid on;
axis equal;
figure
plot(x_h, y_h, 'g', 'LineWidth', 2, 'DisplayName', 'harmonic');
title('Harmonic Cam Profile');
xlabel('X (cm)');
ylabel('Y (cm)');
legend;
grid on;
axis equal;