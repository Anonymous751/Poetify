"use client";

import { useState } from "react";
import { Formik, Form, Field } from "formik";
import * as Yup from "yup";
import { FaEye, FaEyeSlash } from "react-icons/fa";
import { FaGoogle, FaGithub, FaLinkedin } from "react-icons/fa";
import Button from "@/app/components/ui/Button";

// ⭐ GREEN FOCUS INPUT UI
const getInputClasses = (error) => `
  w-full p-3 mt-1 rounded-lg border bg-transparent outline-none
  transition text-primary
  ${
    error
      ? "border-red-500 focus:ring-2 focus:ring-red-400"
      : "border-primary focus:ring-2 focus:ring-[var(--color-focus)] dark:focus:ring-[var(--color-focus-dark)]"
  }
`;

export default function LoginForm() {
  const [showPassword, setShowPassword] = useState(false);

  const initialValues = {
    username: "",
    password: "",
  };

  const validationSchema = Yup.object({
    username: Yup.string().required("Username is required").min(2),
    password: Yup.string().required("Password is required"),
  });

  const handleSubmit = (values) => {
    console.log("Login Attempt:", values);
    alert("Login Successful!");
  };

  return (
    <div
      className="
        max-w-md mx-auto p-8 mt-10 rounded-2xl shadow-lg
        bg-primary border border-primary
        transition-colors duration-300
      "
    >
      <h1 className="text-3xl font-bold text-primary text-center mb-6">
        Welcome Back
      </h1>

      <Formik initialValues={initialValues} validationSchema={validationSchema} onSubmit={handleSubmit}>
        {({ errors, touched }) => (
          <Form className="space-y-6">

            {/* Username */}
            <div>
              <label className="text-primary font-medium">Username</label>

              <Field name="username">
                {({ field, meta }) => (
                  <>
                    <input {...field} type="text" className={getInputClasses(meta.error && meta.touched)} />

                    {meta.touched && meta.error && (
                      <p className="text-red-500 text-sm mt-1">⚠️ {meta.error}</p>
                    )}
                  </>
                )}
              </Field>
            </div>

            {/* Password */}
            <div>
              <label className="text-primary font-medium">Password</label>

              <Field name="password">
                {({ field, meta }) => (
                  <>
                    <div className="relative">
                      <input
                        {...field}
                        type={showPassword ? "text" : "password"}
                        className={getInputClasses(meta.error && meta.touched) + " pr-10"}
                      />

                      <span
                        className="absolute top-4 right-3 text-primary cursor-pointer"
                        onClick={() => setShowPassword(!showPassword)}
                      >
                        {showPassword ? <FaEyeSlash /> : <FaEye />}
                      </span>
                    </div>

                    {meta.touched && meta.error && (
                      <p className="text-red-500 text-sm mt-1">⚠️ {meta.error}</p>
                    )}
                  </>
                )}
              </Field>
            </div>

            {/* Forgot Password */}
            <div className="text-right">
              <a href="#" className="text-secondary hover-accent text-sm font-medium">
                Forgot Password?
              </a>
            </div>

            {/* Submit Button */}
            {/* Login Button */}
<Button type="submit" variant="solid">Login</Button>

            {/* Continue with */}
            <div className="flex items-center justify-center gap-2 text-secondary">
              <span className="h-px w-1/4 bg-secondary"></span>
              or continue with
              <span className="h-px w-1/4 bg-secondary"></span>
            </div>

            {/* Social Buttons */}
            <div className="flex flex-col gap-3 mt-4">
              <button className="flex items-center justify-center gap-3 p-3 rounded-xl border border-primary hover-bg-accent transition text-primary">
                <FaGoogle size={20} /> Sign in with Google
              </button>

              <button className="flex items-center justify-center gap-3 p-3 rounded-xl border border-primary hover-bg-accent transition text-primary">
                <FaGithub size={20} /> Sign in with GitHub
              </button>

              <button className="flex items-center justify-center gap-3 p-3 rounded-xl border border-primary hover-bg-accent transition text-primary">
                <FaLinkedin size={20} /> Sign in with LinkedIn
              </button>
            </div>

          </Form>
        )}
      </Formik>
    </div>
  );
}
