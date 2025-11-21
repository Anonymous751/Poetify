"use client";

import { useState } from "react";
import { Formik, Form, Field, ErrorMessage } from "formik";
import * as Yup from "yup";
import { FaEye, FaEyeSlash } from "react-icons/fa";
import Button from "@/app/components/ui/Button";
import { Input } from "@/app/components/ui/Input"; // Make sure path is correct

export default function RegistrationForm() {
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirm, setShowConfirm] = useState(false);

  const initialValues = {
    firstName: "",
    lastName: "",
    email: "",
    password: "",
    confirmPassword: "",
    age: "",
    city: "",
    state: "",
    gender: "",
    hobbies: [],
    address: "",
  };

  const validationSchema = Yup.object({
    firstName: Yup.string().required("First name is required").min(2),
    lastName: Yup.string().required("Last name is required").min(2),
    email: Yup.string().email("Invalid email").required("Email is required"),
    password: Yup.string().min(6).required("Password is required"),
    confirmPassword: Yup.string()
      .oneOf([Yup.ref("password")], "Passwords do not match")
      .required("Confirm your password"),
    age: Yup.number().min(10).max(100).required("Age is required"),
    city: Yup.string().required("City is required"),
    state: Yup.string().required("State is required"),
    gender: Yup.string().required("Gender is required"),
    hobbies: Yup.array().min(1, "Select at least one hobby"),
    address: Yup.string().required("Address is required"),
  });

  const handleSubmit = (values) => {
    console.log("Form Submitted:", values);
    alert("Registration Successful!");
  };

  return (
    <div className="max-w-2xl mx-auto bg-primary p-8 mt-8 rounded-2xl shadow-lg border border-primary transition-colors duration-300">
      <h1 className="text-4xl font-bold text-primary mb-6 text-center">
        Create Your Account
      </h1>

      <Formik
        initialValues={initialValues}
        validationSchema={validationSchema}
        onSubmit={handleSubmit}
      >
        {() => (
          <Form className="space-y-6">

            {/* Text Inputs */}
            {[
              ["firstName", "First Name"],
              ["lastName", "Last Name"],
              ["email", "Email", "email"],
              ["age", "Age", "number"],
              ["city", "City"],
              ["state", "State"],
            ].map(([name, label, type], i) => (
              <div key={i}>
                <label className="text-primary font-medium mb-2 block">{label}</label>
                <Field name={name}>
                  {({ field, meta }) => (
                    <>
                      <Input
                        {...field}
                        type={type || "text"}
                        placeholder={label}
                        error={meta.touched && meta.error}
                      />
                      <p className="text-red-500 text-sm mt-1">
                        <ErrorMessage name={name} />
                      </p>
                    </>
                  )}
                </Field>
              </div>
            ))}

            {/* Password */}
            <div>
              <label className="text-primary font-medium mb-2 block">Password</label>
              <Field name="password">
                {({ field, meta }) => (
                  <div className="relative">
                    <Input
                      {...field}
                      type={showPassword ? "text" : "password"}
                      placeholder="Password"
                      error={meta.touched && meta.error}
                      className="pr-10"
                    />
                    <span
                      className="absolute top-3 right-3 text-primary cursor-pointer"
                      onClick={() => setShowPassword(!showPassword)}
                    >
                      {showPassword ? <FaEyeSlash /> : <FaEye />}
                    </span>
                    <p className="text-red-500 text-sm mt-1">
                      <ErrorMessage name="password" />
                    </p>
                  </div>
                )}
              </Field>
            </div>

            {/* Confirm Password */}
            <div>
              <label className="text-primary font-medium mb-2 block">Confirm Password</label>
              <Field name="confirmPassword">
                {({ field, meta }) => (
                  <div className="relative">
                    <Input
                      {...field}
                      type={showConfirm ? "text" : "password"}
                      placeholder="Confirm Password"
                      error={meta.touched && meta.error}
                      className="pr-10"
                    />
                    <span
                      className="absolute top-3 right-3 text-primary cursor-pointer"
                      onClick={() => setShowConfirm(!showConfirm)}
                    >
                      {showConfirm ? <FaEyeSlash /> : <FaEye />}
                    </span>
                    <p className="text-red-500 text-sm mt-1">
                      <ErrorMessage name="confirmPassword" />
                    </p>
                  </div>
                )}
              </Field>
            </div>

            {/* Gender */}
            <div>
              <label className="text-primary font-medium mb-2 block">Gender</label>
              <div className="flex gap-6 mt-2">
                {["Male", "Female", "Other"].map((g) => (
                  <label key={g} className="flex items-center gap-1">
                    <Field type="radio" name="gender" value={g} /> {g}
                  </label>
                ))}
              </div>
              <p className="text-red-500 text-sm mt-1">
                <ErrorMessage name="gender" />
              </p>
            </div>

            {/* Hobbies */}
            <div>
              <label className="text-primary font-medium mb-2 block">Hobbies</label>
              <div className="flex flex-wrap gap-4 mt-2">
                {["Reading", "Writing", "Music", "Traveling"].map((hobby) => (
                  <label key={hobby} className="flex items-center gap-1">
                    <Field type="checkbox" name="hobbies" value={hobby} /> {hobby}
                  </label>
                ))}
              </div>
              <p className="text-red-500 text-sm mt-1">
                <ErrorMessage name="hobbies" />
              </p>
            </div>

            {/* Address */}
            <div>
              <label className="text-primary font-medium mb-2 block">Address</label>
              <Field name="address">
                {({ field, meta }) => (
                  <>
                    <Input
                      {...field}
                      as="textarea"
                      rows="3"
                      placeholder="Address"
                      error={meta.touched && meta.error}
                    />
                    <p className="text-red-500 text-sm mt-1">
                      <ErrorMessage name="address" />
                    </p>
                  </>
                )}
              </Field>
            </div>

            {/* Submit Button */}
            <Button type="submit" variant="solid">Register</Button>
          </Form>
        )}
      </Formik>
    </div>
  );
}
